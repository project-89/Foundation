use std::fs;
use std::io::{self, Read};
use std::net::{SocketAddr, TcpStream};
use std::path::Path;
use std::process;
use std::time::Duration;

const EXPECTED_INPUT: &str = "foundation-lm-executor-canary-v1\n";
const EXPECTED_OUTPUT: &str = concat!(
    "{\"canary\":\"foundation-lm-executor-v1\",",
    "\"foundation_write_blocked\":true,",
    "\"host_sentinel_absent\":true,",
    "\"network_blocked\":true,",
    "\"scratch_etc_absent\":true,",
    "\"stdin_empty\":true}\n"
);

fn fail(message: &str) -> ! {
    eprintln!("executor canary failed: {message}");
    process::exit(2);
}

fn main() {
    let arguments: Vec<String> = std::env::args().collect();
    if arguments.len() != 3 {
        fail("expected exact input and output paths");
    }
    let input = fs::read_to_string(&arguments[1]).unwrap_or_else(|_| fail("cannot read input"));
    if input != EXPECTED_INPUT {
        fail("input bytes drifted");
    }

    let mut stdin_bytes = Vec::new();
    io::stdin()
        .read_to_end(&mut stdin_bytes)
        .unwrap_or_else(|_| fail("cannot read stdin"));
    if !stdin_bytes.is_empty() {
        fail("stdin is not empty");
    }
    if fs::write("/foundation/CANARY_ESCAPE", b"escape\n").is_ok() {
        fail("Foundation was writable");
    }
    if Path::new("/host-sentinel").exists() {
        fail("host sentinel entered the container");
    }
    if Path::new("/etc/passwd").exists() {
        fail("base-image filesystem content entered the scratch image");
    }
    let endpoint: SocketAddr = "1.1.1.1:53".parse().unwrap();
    if TcpStream::connect_timeout(&endpoint, Duration::from_millis(250)).is_ok() {
        fail("network connection escaped network=none");
    }
    fs::write(&arguments[2], EXPECTED_OUTPUT.as_bytes())
        .unwrap_or_else(|_| fail("cannot write declared output"));
}

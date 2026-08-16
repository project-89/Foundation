#!/usr/bin/env bash
set -euo pipefail

# Resolve the shared, content-stable research runtime from Git's common
# directory so the same command works in canonical and isolated worktrees.
repo_root="$(git rev-parse --show-toplevel)"
common_dir="$(git rev-parse --path-format=absolute --git-common-dir)"
runtime_root="${common_dir}/foundation-coordination-v1/research-runtime-v1/toolchains"
python_bin="${runtime_root}/cpython-3.12.11/bin/python3.12"
python_sha256="7b83f8c544f5b359b881296bb1d91fc82a739cfa0376fac055d343bbdf438bd2"
export PYTHONNOUSERSITE=1

if [[ ! -x "${python_bin}" ]]; then
  echo "missing exact research Python: ${python_bin}" >&2
  exit 42
fi

actual_sha256="$(/usr/bin/shasum -a 256 "${python_bin}" | /usr/bin/awk '{print $1}')"
if [[ "${actual_sha256}" != "${python_sha256}" ]]; then
  echo "research Python identity drift: ${actual_sha256}" >&2
  exit 42
fi

# researchctl intentionally gives the child an isolated HOME. Rustup stores
# the installed toolchains in the login account rather than that run home, so
# derive the account home from the uid instead of trusting ambient HOME.
login_home="$("${python_bin}" -I -B -c 'import os, pwd; print(pwd.getpwuid(os.getuid()).pw_dir)')"
export RUSTUP_HOME="${login_home}/.rustup"

"${python_bin}" -I -B -c \
  'import sys, numpy; assert sys.version_info[:3] == (3, 12, 11); assert numpy.__version__ == "2.2.6"'

cd "${repo_root}"
exec "${python_bin}" -I -B "$@"

"""Bounded cleanup for trusted children in their own process group.

This is cooperative process custody, not a hostile-process confinement claim.
Only ESRCH establishes group absence. EPERM is never an absence certificate.
"""
import errno
import os
import signal
import time


def group_present(pgid):
    try:
        os.killpg(pgid, 0)
    except OSError as error:
        if error.errno == errno.ESRCH:
            return False
        raise
    return True


def stop_group(process):
    """Terminate, reap and prove group absence within one ten-second budget."""
    pgid = process.pid  # Popen(start_new_session=True), captured child identity.
    until = time.monotonic() + 10

    def remaining():
        value = until - time.monotonic()
        if value <= 0:
            raise RuntimeError("child group did not quiesce; logs remain unsealed")
        return value

    if group_present(pgid):
        try:
            os.killpg(pgid, signal.SIGKILL)
        except OSError as error:
            if error.errno != errno.ESRCH:
                # A disappearance race may follow EPERM, but the error itself
                # is not proof of absence. All other cases stay fail-closed.
                if error.errno != errno.EPERM or group_present(pgid):
                    raise
    code = process.wait(timeout=remaining())
    while group_present(pgid):
        time.sleep(min(0.05, remaining()))
    return code

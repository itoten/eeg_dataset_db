"""An exclusive lock on a file, shared by every process on this machine, on Linux, macOS and Windows.

polite.py and zenodo_client.py hold it while they wait out the gap between requests and send one,
so two harvest scripts running at once still ask a site one request at a time.
"""
import contextlib
import os
import time

try:
    import fcntl
except ImportError:  # Windows
    fcntl = None
    import msvcrt


@contextlib.contextmanager
def locked(path):
    """Block until this process holds the lock on `path` (created if missing); release it on exit."""
    with open(path, "a+") as f:
        if fcntl:
            fcntl.flock(f, fcntl.LOCK_EX)  # released when the file is closed
            yield
            return
        # msvcrt locks a byte range: every process locks byte 0, so they all compete for the same byte.
        # LK_LOCK gives up after about 10 s with OSError; keep trying, since a request can take longer.
        f.seek(0)
        while True:
            try:
                msvcrt.locking(f.fileno(), msvcrt.LK_LOCK, 1)
                break
            except OSError:
                time.sleep(0.5)
        try:
            yield
        finally:
            f.seek(0)
            msvcrt.locking(f.fileno(), msvcrt.LK_UNLCK, 1)

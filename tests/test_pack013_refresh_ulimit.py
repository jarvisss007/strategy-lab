"""PACK-013 applied to refresh_all.sh (audit 12-29): launchd's soft open-file limit (256) made positions_data.py die with
"[Errno 24] Too many open files" 517 times in December. The script must raise the limit before its first child runs, and the line
must actually raise it from a 256 soft limit. Runs bash only; nothing in the refresh is executed."""
import os, subprocess

SCRIPT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "refresh_all.sh")


def _lines():
    return open(SCRIPT, encoding="utf-8").read().splitlines()


def test_the_limit_is_raised_before_any_child_runs():
    lines = _lines()
    ul = [i for i, l in enumerate(lines) if l.startswith("ulimit -n 4096")]
    first_child = next(i for i, l in enumerate(lines) if not l.lstrip().startswith("#") and ("/opt/anaconda3/bin/python" in l or "git " in l))
    assert len(ul) == 1 and ul[0] < first_child
    assert "PACK-013" in lines[ul[0]] and "refresh.log" in lines[ul[0]]           # loud, to the log, if the raise is refused


def test_the_line_raises_a_256_soft_limit():
    line = next(l for l in _lines() if l.startswith("ulimit -n 4096"))
    line = line.split(" || ")[0]                                                   # the raise itself, without the log redirect
    out = subprocess.run(["/bin/bash", "-c", f"ulimit -Sn 256; {line}; ulimit -Sn"], capture_output=True, text=True, check=True)
    assert out.stdout.strip() == "4096"

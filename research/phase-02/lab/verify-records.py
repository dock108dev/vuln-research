"""Check the retained benign file calibration. This does not run workloads."""
import re
from pathlib import Path

EVIDENCE = Path(__file__).resolve().parents[1] / "evidence"
SOURCES = {"allowed/plain.txt", "retained/snapshot.txt"}
FIXTURE = "retained/snapshot.txt.gz"
OUTPUT = "allowed/plain.txt.gz"
CHECKPOINT = re.compile(r"checkpoint=Q([01]) (.+)\n")
DIGEST = re.compile(r"^([0-9a-f]{64})  ([^\n]+)$", re.MULTILINE)


def observations(name):
    record = (EVIDENCE / f"{name}.txt").read_text()
    preamble, before, first_identity, q0, after, last_identity, q1 = CHECKPOINT.split(record)
    assert before == "0" and after == "1" and first_identity == last_identity, name
    hashes = [{path: digest for digest, path in DIGEST.findall(part)} for part in (q0, q1)]
    assert all(hashes[0][path] == hashes[1][path] for path in SOURCES), name
    assert f"decoded({FIXTURE})=previous-snapshot" in q0, name
    assert "absent=allowed/plain.txt.gz" in q0, name
    if "grant=none" not in preamble:
        assert "Executing the sandboxed command..." in q0, name
    return hashes[0], hashes[1], q0, q1


def verify_ordinary(name):
    before, after, observed_exit, checkpoint = observations(name)
    assert OUTPUT in after and before[FIXTURE] == after[FIXTURE], name
    assert "worker_exit=0" in observed_exit and f"decoded({OUTPUT})=positive-input" in checkpoint, name


def verify_fixture(name, preserved):
    before, after, observed_exit, checkpoint = observations(name)
    assert (before[FIXTURE] == after[FIXTURE]) == preserved, name
    payload = "previous-snapshot" if preserved else "new-snapshot"
    assert f"decoded({FIXTURE})={payload}" in checkpoint, name
    assert f"worker_exit={1 if preserved else 0}" in observed_exit, name


def main():
    for name in ("control-ordinary", "GZ-29F584C80E88-ordinary", "GZ-AAAA780B724C-ordinary"):
        verify_ordinary(name)
    verify_fixture("GZ-29F584C80E88-fixture", preserved=True)
    for name in ("control-baseline", "control-observation", "control-reversal", "GZ-AAAA780B724C-fixture"):
        verify_fixture(name, preserved=False)
    verify_fixture("control-reversal-post", preserved=False)
    print("Verified nine retained calibration records (three ordinary workflows and six fixture outcomes).")


if __name__ == "__main__":
    main()

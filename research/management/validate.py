"""Validate the Phase 1 research packet and, optionally, its tagged submission."""
import argparse
import csv
import hashlib
import json
import re
import subprocess
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[2]
RESEARCH = ROOT / "research"
MANAGEMENT = RESEARCH / "management"
PHASE = RESEARCH / "phase-01"
SOURCE_ID = re.compile(r"\b[ALST]-S\d{2}\b")
LINK = re.compile(r"\[[^\]\n]+\]\(([^\s()]+)\)")


def load(path):
    return json.loads(path.read_text())


def validate_links(docs):
    count = 0
    for path, content in docs.items():
        for link in LINK.findall(content):
            target = urlsplit(link)
            if target.scheme or target.netloc:
                continue
            local = (path.parent / unquote(target.path)).resolve() if target.path else path
            assert local.exists(), f"{path.relative_to(ROOT)} -> {link}"
            if target.fragment and local.suffix == ".md":
                article = docs[local]
                headings = re.findall(r"^#{1,6} (.+)$", article, re.MULTILINE)
                anchors = set(re.findall(r'\bid="([^"]+)"', article))
                anchors.update(re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings)
                assert unquote(target.fragment) in anchors, f"{path.relative_to(ROOT)} -> {link}"
            count += 1
    return count


def index(rows):
    result = {row["id"]: row for row in rows}
    assert len(result) == len(rows), "Duplicate record ID"
    return result


def validate_dependencies(tasks, edges):
    def traverse(current, trail):
        assert current not in trail, f"Dependency cycle at {current}"
        for predecessor in tasks[current]["dependencies"]:
            traverse(predecessor, trail | {current})

    expected = {(up, key) for key, task in tasks.items() for up in task["dependencies"]}
    assert expected == {(edge["upstream"], edge["downstream"]) for edge in edges}
    for key in tasks:
        traverse(key, set())


def verify_revision(tag):
    def git(*args):
        return subprocess.check_output(["git", *args], cwd=ROOT)

    tag_commit = git("rev-parse", f"{tag}^{{commit}}").decode().strip()
    register = json.loads(git("show", f"{tag_commit}:research/management/acceptance-register.json"))
    assert tag == register["repository"]["submission_tag"]
    base_commit = register["repository"]["evidence_commit"]
    assert git("rev-parse", f"{tag_commit}^").decode().strip() == base_commit
    for entry in register["submissions"]:
        for record in entry["repository_references"]:
            path = record["path"]
            committed = git("show", f"{record['revision']}:{path}")
            assert committed == git("show", f"{tag_commit}:{path}"), path
            if record["sha256"] is not None:
                assert hashlib.sha256(committed).hexdigest() == record["sha256"], path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--tag", help="Verify the exact tagged submission and its evidence revisions")
    args = parser.parse_args()

    docs = {path: path.read_text() for path in sorted(RESEARCH.rglob("*.md"))}
    links = validate_links(docs)
    registry = load(PHASE / "prior-art/registry.json")
    sources = index(registry["sources"])
    implementations = index(registry["implementations"])
    expected_fields = set(next(iter(implementations.values())))
    for row in implementations.values():
        assert set(row) == expected_fields and all(row.values()), row["id"]
        assert set(row["source_refs"]) <= sources.keys(), row["id"]

    bib = (PHASE / "references.bib").read_text()
    keys = re.findall(r"^@[a-z]+\{([\w-]+),", bib, re.MULTILINE)
    assert len(set(keys)) == len(keys) and set(sources) <= set(keys)
    referenced = set(SOURCE_ID.findall("\n".join(docs.values())))
    assert referenced <= set(keys), sorted(referenced - set(keys))
    matrices = {}
    for relative, prefix in [("vulnerability-classification/matrix.csv", "V"), ("gap-analysis/matrix.csv", "G")]:
        matrix_path = PHASE / relative
        with matrix_path.open(newline="") as matrix:
            rows = index(list(csv.DictReader(matrix)))
        doc = docs[matrix_path.with_name("README.md")]
        assert set(rows) == set(re.findall(r"\b"+prefix+r"\d\d\b", doc)) and all(all(row.values()) for row in rows.values())
        matrices[prefix] = len(rows)

    tasks = index(load(MANAGEMENT / "tasks.json")["tasks"])
    register = load(MANAGEMENT / "acceptance-register.json")
    submissions = index(register["submissions"])
    deliverables = {item for task in tasks.values() for item in task["deliverables"]}
    assert set(submissions) == set(tasks) | deliverables
    for key, task in tasks.items():
        assert task["status"] == submissions[key]["operational_status"]
    for row in submissions.values():
        assert all((ROOT / path).is_file() for path in row["supporting_evidence"]), row["id"]
        pi = row["principal_investigator"]
        if row["acceptance_status"] == "Pending PI decision":
            assert all(value is None for value in pi.values()), row["id"]
        if row["acceptance_status"] == "Accepted":
            assert row["operational_status"] == pi["decision"] == "Accepted", row["id"]
            assert all(pi[key] for key in ("accepted_revision", "evidence_reviewed", "acceptance_date", "authorization")), row["id"]
            assert pi["accepted_revision"]["artifact_references"] == row["repository_references"], row["id"]
    if register["phase_status"] == "Officially Complete":
        assert register["phase_closure"]["authorized_by"] == "Principal Investigator"
        assert all(row["acceptance_status"] in {"Accepted", "Waived"} for row in submissions.values())
    validate_dependencies(tasks, load(MANAGEMENT / "dependencies.json")["edges"])
    if args.tag:
        assert args.tag == register["repository"]["submission_tag"]
        verify_revision(args.tag)
    print(f"{len(docs)} Markdown documents and {links} local links/anchors")
    print(f"{len(implementations)} implementations, {len(sources)} registry sources, {len(keys)} bibliography records")
    print(f"{matrices['V']} vulnerability rows, {matrices['G']} ranked gap rows")
    print(f"{len(tasks)} acyclic task records and {len(submissions)} submission records")
    if args.tag:
        print("Tagged submission, evidence commit and artifact SHA-256 values verified")


if __name__ == "__main__":
    main()

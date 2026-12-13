"""Refresh only the two explicitly marked public contribution counters."""
import json
import re
import subprocess
import sys
from pathlib import Path

QUERY = "repo:totec448-spec/chat-on-steroids is:pr is:merged author:lavalava45"
FILES = (Path("README.md"), Path("portfolio/upstream-contributions.md"))
MARKER = "<!-- cos-merged-pr-count -->"
LINE = re.compile(
    r"(?m)^([^\n]*?)\b([0-9]+)(?= merged (?:PRs|pull requests)\b)"
    r"([^\n]*<!-- cos-merged-pr-count -->)$"
)


def validated_count(payload):
    count = payload.get("total_count")
    if payload.get("incomplete_results") is not False:
        raise ValueError("GitHub search is incomplete")
    if type(count) is not int or count < 0:
        raise ValueError("Invalid merged PR count")
    return count


def render(content, count):
    if type(count) is not int or count < 0:
        raise ValueError("Invalid merged PR count")
    if content.count(MARKER) != 1:
        raise ValueError("Expected exactly one counter marker per file")
    updated, matches = LINE.subn(
        lambda m: m.group(1) + str(count) + m.group(3), content
    )
    if matches != 1:
        raise ValueError("Could not locate the marked counter line")
    return updated


def self_test():
    a = "- **28 merged pull requests** to COS. " + MARKER + "\n"
    b = "GitHub lists **28 merged PRs** in COS. " + MARKER + "\n"
    assert render(a, 30) == a.replace("28", "30")
    assert render(b, 30) == b.replace("28", "30")
    assert render(a, 28) == a
    assert validated_count({"incomplete_results": False, "total_count": 0}) == 0
    for content in ("unmarked text", a + a, "bad " + MARKER):
        try:
            render(content, 30)
        except ValueError:
            pass
        else:
            raise AssertionError("Invalid marker accepted")
    for payload in (
        {"incomplete_results": True, "total_count": 30},
        {"incomplete_results": False, "total_count": -1},
        {"incomplete_results": False, "total_count": True},
        {"incomplete_results": False, "total_count": "30"},
    ):
        try:
            validated_count(payload)
        except ValueError:
            pass
        else:
            raise AssertionError("Invalid API data accepted")
    print("Counter self-tests passed (11 checks)")


def main():
    result = subprocess.run(
        ["gh", "api", "--method", "GET", "search/issues",
         "-f", "q=" + QUERY, "-f", "per_page=1"],
        check=True, capture_output=True, text=True,
    )
    count = validated_count(json.loads(result.stdout))
    originals = {path: path.read_bytes().decode("utf-8") for path in FILES}
    updated = {path: render(text, count) for path, text in originals.items()}
    for path, content in updated.items():
        if content != originals[path]:
            path.write_bytes(content.encode("utf-8"))
    print(f"Verified merged COS PR count: {count}")


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        self_test()
    elif not sys.argv[1:]:
        main()
    else:
        raise SystemExit("Usage: update-contribution-count.py [--self-test]")

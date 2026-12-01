"""Deterministic clause-triage helper for the reviewing-contract-clauses skill.

Run by a user or CI, not by the skill itself (the skill has no shell tool).
Usage: python -B clause_scan.py PATH_TO_CONTRACT_TEXT
Read-only. Stdlib only. Prints JSON (leads, not verdicts) to stdout.
Exit codes: 0 ok, 2 guard failure (message on stderr, fail closed).

Clause headings: a number such as 1, 2.1 or 3.2.1 followed by a title, or the words Article, Section or Clause followed by a number or a
roman numeral. A title may start lowercase only after a dot, bracket or colon.
A wrapped line that begins with a number and a capital letter
can be mistaken for a heading; number the contract cleanly to avoid this.
"""
import json
import re
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data" / "patterns.json"
TOPIC_KEYS = ("id", "name", "present")
RISK_KEYS = ("id", "topic", "severity", "regex", "message")


def guard(msg):
    sys.stderr.write("GUARD: " + msg + "\n")
    sys.exit(2)


def _need(cond, what):
    if not cond:
        raise ValueError(what)


def _check_regex(rx, what):
    _need(isinstance(rx, str), what + " must be a string")
    re.search(rx, "")


def parse_config(raw):
    """Parse and validate pattern data from a JSON string; raises ValueError on any problem."""
    cfg = json.loads(raw)
    _need(isinstance(cfg, dict), "top level must be an object")
    limits = cfg.get("limits")
    _need(isinstance(limits, dict), "limits must be an object")
    for key in ("max_bytes", "max_line_chars"):
        val = limits.get(key)
        _need(isinstance(val, int) and not isinstance(val, bool) and val > 0,
              "limits.%s must be a positive integer" % key)
    heading = cfg.get("clause_heading")
    _check_regex(heading, "clause_heading")
    groups = re.match(heading + "|", "").re.groups
    _need(groups >= 1, "clause_heading needs at least one capture group")
    for name, keys in (("topics", TOPIC_KEYS), ("risks", RISK_KEYS)):
        items = cfg.get(name)
        _need(isinstance(items, list) and items, name + " must be a non-empty list")
        for item in items:
            _need(isinstance(item, dict), name + " entries must be objects")
            for key in keys:
                _need(isinstance(item.get(key), str), "%s entry needs string %s" % (name, key))
            _check_regex(item["present" if name == "topics" else "regex"], name + " pattern")
    for item in cfg["topics"]:
        _need(isinstance(item.get("required"), bool), "topics entry needs boolean required")
    return cfg


def load_config():
    try:
        return parse_config(DATA.read_text(encoding="utf-8"))
    except (OSError, ValueError, TypeError, KeyError, IndexError, re.error) as exc:
        guard("pattern data unreadable or invalid: %s" % exc)


def check_raw(raw):
    """Validate raw bytes and return decoded text; exits with a guard message on failure."""
    if b"\x00" in raw:
        guard("binary input rejected")
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        guard("input is not valid UTF-8")
    if not text.strip():
        guard("input is empty")
    return text


def read_contract(arg, max_bytes):
    path = Path(arg)
    if not path.is_file():
        guard("path is missing or not a regular file")
    if path.stat().st_size > max_bytes:
        guard("input larger than %d bytes; split the contract" % max_bytes)
    return check_raw(path.read_bytes())


def shorten(text, limit):
    return text.strip()[:limit]


def segment(text, heading_rx):
    """Return clauses as dicts: number, start line, end line, text. Case flags live in the pattern."""
    clauses = []
    cur = None
    for no, line in enumerate(text.splitlines(), start=1):
        m = re.match(heading_rx, line)
        if m:
            number = next((g for g in m.groups() if g), None)
            if number is None:
                guard("clause_heading matched without a captured number")
            cur = {"number": number, "start": no, "end": no, "lines": [line]}
            clauses.append(cur)
        elif cur is not None:
            cur["end"] = no
            cur["lines"].append(line)
    for c in clauses:
        c["text"] = "\n".join(c.pop("lines"))
    return clauses


def clause_at(clauses, line_no):
    found = None
    for c in clauses:
        if c["start"] <= line_no <= c["end"]:
            found = c["number"]
    return found


def analyze(text, cfg):
    """Pure function: contract text in, result dict out. Exits with a guard message if unnumbered."""
    clauses = segment(text, cfg["clause_heading"])
    if not clauses:
        guard("no numbered clause headings found; paste or convert the contract to numbered text")
    limit = cfg["limits"]["max_line_chars"]
    topics = {}
    for t in cfg["topics"]:
        hits = [c["number"] for c in clauses if re.search(t["present"], c["text"])]
        topics[t["id"]] = {"name": t["name"], "required": t["required"],
                           "present": bool(hits), "clauses": hits}
    missing = sorted(k for k, v in topics.items() if v["required"] and not v["present"])
    leads = []
    for no, line in enumerate(text.splitlines(), start=1):
        for r in cfg["risks"]:
            if re.search(r["regex"], line):
                leads.append({"id": r["id"], "topic": r["topic"], "severity": r["severity"],
                              "clause": clause_at(clauses, no), "line": no,
                              "text": shorten(line, limit), "message": r["message"]})
    return {
        "clauses": [{"number": c["number"], "lines": [c["start"], c["end"]]} for c in clauses],
        "topics": topics,
        "missing_required_topics": missing,
        "leads": leads,
        "note": "Leads only. Read the clause in context and compare with the playbook before reporting.",
    }


def main():
    if len(sys.argv) != 2:
        guard("expected exactly one argument: path to contract text (txt or md)")
    cfg = load_config()
    text = read_contract(sys.argv[1], cfg["limits"]["max_bytes"])
    print(json.dumps(analyze(text, cfg), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
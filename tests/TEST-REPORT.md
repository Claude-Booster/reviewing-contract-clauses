# Test report

Run: `python -B tests/run_tests.py`

- Unit tests: 49 run, 49 passed, 0 failed. Coverage: helper golden output, clean contract, injection built at test time, guard paths, in-memory binary, non-UTF-8, empty, huge, unicode, CRLF and BOM edges, broken pattern data fail-closed (12 variants), false-hit and false-miss regressions, heading styles without a case flag, severity consistency between rubric, playbook and patterns, frontmatter validator, forbidden strings and hidden characters, SVG static check, eval schema, worked-example checklist.
- Eval scenarios: 6 in `tests/eval.json`; the injection scenario carries inline text, one scenario points at a deliberately missing file for the guard case.
- SkillSpector static scan (default stage, no LLM), full folder, no baseline: findings 0, risk 0 SAFE, completeness complete.
- LLM stage not run (coordinator runs it).
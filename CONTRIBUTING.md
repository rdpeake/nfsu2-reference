# Contributing

**Corrections are very welcome. Please open an ISSUE, not a pull request.**

Pull requests are closed automatically. The header, `selftest.c`,
`symbols.tsv`, `ADDRESSES.md`, `CLASSES.md` and `verify/expected.json` are
GENERATED together, and each release is checked as a set: the self-test, a
compile of a working mod against the header, and `verify.py` run against the
real binary. A merged edit to a generated file would be overwritten by the
next release. The prose documents are written here, but corrections to them
still start as issues so that the header and the prose stay in step.

## What makes a great issue

- **The address or offset**, and what you observed instead.
- **How you observed it** - a disassembly read, a debugger session, a memory
  dump. This matters more than the conclusion.
- **Your build.** Run `python3 verify.py SPEED2.EXE` and paste its summary;
  every address here is for one binary.

Disagreements are the most valuable thing you can send. If something here
contradicts what you see, that is worth knowing.

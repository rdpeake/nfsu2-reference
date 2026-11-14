#!/usr/bin/env python3
"""verify.py - check that YOUR copy of SPEED2.EXE is the binary nfsu2.h describes.

    python3 verify.py SPEED2.EXE                      exe, plus GLOBAL/GLOBALB.BUN
                                                      beside it if present
    python3 verify.py SPEED2.EXE --bun PATH           name the bundle explicitly
    python3 verify.py SPEED2.EXE --game-dir DIR       DIR/GLOBAL/GLOBALB.BUN
    python3 verify.py SPEED2.EXE --only code,hash     only some kinds of check
    python3 verify.py SPEED2.EXE --json               machine-readable result
    python3 verify.py SPEED2.EXE -q                   failures and a summary only

Every address in nfsu2.h is for ONE binary. The quick test is its SHA-256; this
tool goes further and checks the header ENTRY BY ENTRY, so that on a different
build it can tell you which addresses still hold and which do not.

WHAT IS CHECKED, and against what. `verify/expected.json` holds, for each entry,
the SHA-256 of a few bytes of the pinned binary - never the bytes themselves, so
this repository ships no game code or data. Kinds:

    code    NFSU2_FN_* / NFSU2_SITE_*: a window of 8..32 bytes at the address
            (the function's length, capped at 32). For a function, an ADVISORY
            check too: the bytes just before it should end code (ret / int3 /
            nop padding, or a 16-byte boundary). A miss is a WARN, not a FAIL.
    data    read-only data (.rdata, e.g. vtables): 16 bytes at the address.
    string  NFSU2_STR_*: the NUL-terminated string at the address.
    hash    a string hash: the game's hash (h0 = 0xFFFFFFFF, h = h*33 + c, the
            function at 0x0043DB50) recomputed from its source string. Needs no
            file at all - it checks the header's arithmetic.
    bun     a GLOBAL/GLOBALB.BUN table: its section is found by walking the
            bundle's chunks, then its size, record stride, record count and
            digest are compared.
    header  nfsu2.h beside this script still defines each checked name with the
            value expected.json was generated from (catches a stale copy).

EXIT STATUS
    0   the exe is the pinned build and every check passed
    1   the exe is the pinned build and at least one check FAILED
    2   usage error, or a file could not be read
    3   the exe is NOT the pinned build; the checks ran anyway and the report
        says which entries still hold on your build

Standard library only. MIT licence, like the rest of this repository.
"""
import hashlib
import json
import os
import re
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXPECTED = os.path.join(HERE, "verify", "expected.json")
HEADER = os.path.join(HERE, "nfsu2.h")
KINDS = ("code", "data", "string", "hash", "bun", "header")


def usage(msg):
    """Exit 2 with a one-line reason. Unknown flags land here, never silently."""
    sys.stderr.write("verify.py: %s\n(try --help)\n" % msg)
    sys.exit(2)


def sha256(b):
    return hashlib.sha256(b).hexdigest()


# --------------------------------------------------------------------------
# Command line. Hand-rolled so it needs nothing, and it rejects what it does
# not recognise rather than guessing.
# --------------------------------------------------------------------------
def parse_args(argv):
    opts = {"exe": None, "bun": None, "game_dir": None, "only": set(KINDS),
            "json": False, "quiet": False}
    i = 0
    while i < len(argv):
        a = argv[i]
        if a in ("-h", "--help"):
            print(__doc__)
            sys.exit(0)
        elif a in ("--bun", "--game-dir", "--only"):
            if i + 1 >= len(argv):
                usage("%s needs a value" % a)
            val = argv[i + 1]
            i += 1
            if a == "--bun":
                opts["bun"] = val
            elif a == "--game-dir":
                opts["game_dir"] = val
            else:
                kinds = set(k.strip() for k in val.split(",") if k.strip())
                bad = kinds - set(KINDS)
                if bad or not kinds:
                    usage("--only takes a comma list of %s" % ",".join(KINDS))
                opts["only"] = kinds
        elif a == "--json":
            opts["json"] = True
        elif a in ("-q", "--quiet"):
            opts["quiet"] = True
        elif a.startswith("-"):
            usage("unknown option %r" % a)
        elif opts["exe"] is None:
            opts["exe"] = a
        else:
            usage("unexpected argument %r" % a)
        i += 1
    if opts["exe"] is None:
        usage("name your SPEED2.EXE")
    if opts["bun"] and opts["game_dir"]:
        usage("give --bun or --game-dir, not both")
    return opts


def read_file(path, what):
    try:
        with open(path, "rb") as f:
            return f.read()
    except OSError as e:
        sys.stderr.write("verify.py: cannot read %s %s: %s\n" % (what, path, e.strerror))
        sys.exit(2)


# --------------------------------------------------------------------------
# The PE image: just enough to turn a virtual address into file bytes.
# --------------------------------------------------------------------------
class Image:
    def __init__(self, data):
        self.data = data
        try:
            if data[:2] != b"MZ":
                raise ValueError("no MZ header")
            pe = struct.unpack_from("<I", data, 0x3C)[0]
            if data[pe:pe + 4] != b"PE\0\0":
                raise ValueError("no PE signature")
            nsec = struct.unpack_from("<H", data, pe + 6)[0]
            optsize = struct.unpack_from("<H", data, pe + 20)[0]
            self.base = struct.unpack_from("<I", data, pe + 24 + 28)[0]
            self.sections = []
            for k in range(nsec):
                name, vsize, rva, rawsize, rawoff = struct.unpack_from(
                    "<8sIIII", data, pe + 24 + optsize + 40 * k)
                self.sections.append((self.base + rva, max(vsize, rawsize), rawsize, rawoff))
        except (struct.error, ValueError) as e:
            sys.stderr.write("verify.py: not a PE executable (%s)\n" % e)
            sys.exit(2)

    def read(self, va, n):
        """Up to n bytes at va from the file, or None if va has no file bytes."""
        for start, span, rawsize, rawoff in self.sections:
            if start <= va < start + span:
                rel = va - start
                if rel >= rawsize:
                    return None
                n = min(n, rawsize - rel)
                return self.data[rawoff + rel:rawoff + rel + n]
        return None


def looks_like_start(img, va):
    """Does the code before va end? ret (C3), int3 (CC), nop (90), ret imm16
    (C2 xx 00), or va on a 16-byte boundary. The same rule generated the
    expectation, so a disagreement means the bytes around va moved."""
    b = img.read(va - 3, 3)
    if not b or len(b) < 3:
        return False
    return b[2] in (0xC3, 0xCC, 0x90) or (b[0] == 0xC2 and b[2] == 0x00) or va % 16 == 0


# --------------------------------------------------------------------------
# The game's string hash, and its chunked bundle format.
# --------------------------------------------------------------------------
def cshash(s):
    h = 0xFFFFFFFF
    for c in s.encode("latin-1"):
        h = (h * 33 + c) & 0xFFFFFFFF
    return h


def bun_sections(data):
    """Every chunk in a .bun: [(body offset, id, size)]. A chunk is
    {u32 id; u32 size; body}; an id with the top bit set is a container whose
    body is itself a chain of chunks. id 0 is alignment padding, walked through."""
    out, stack = [], [(0, len(data))]
    while stack:
        off, end = stack.pop()
        while off + 8 <= end:
            cid, size = struct.unpack_from("<II", data, off)
            if off + 8 + size > end:
                break
            out.append((off + 8, cid, size))
            if cid & 0x80000000:
                stack.append((off + 8, off + 8 + size))
            off += 8 + size
    return out


# --------------------------------------------------------------------------
# The checks. Each returns (status, detail): PASS, FAIL, WARN or SKIP.
# --------------------------------------------------------------------------
def check_bytes(img, c):
    va = int(c["va"], 16)
    if c["kind"] == "string":
        b = img.read(va, 512)
        b = b.split(b"\0")[0] if b is not None else None
    else:
        b = img.read(va, c["len"])
    if b is None:
        return "FAIL", "0x%08X has no bytes in this file" % va
    if len(b) != c["len"] or sha256(b) != c["sha256"]:
        return "FAIL", "the %d bytes at 0x%08X differ" % (c["len"], va)
    if c.get("start") and not looks_like_start(img, va):
        return "WARN", "bytes match, but 0x%08X no longer looks like a function start" % va
    return "PASS", ""


def check_hash(c):
    got, want = cshash(c["source"]), int(c["value"], 16)
    if got != want:
        return "FAIL", "hash(%r) = 0x%08X, expected 0x%08X" % (c["source"], got, want)
    return "PASS", ""


def check_bun(bun, secs, c):
    if bun is None:
        return "SKIP", "no GLOBALB.BUN given"
    cid = int(c["id"], 16)
    found = [s for s in secs if s[1] == cid]
    if not found:
        return "FAIL", "section 0x%X is not in the bundle" % cid
    off, _, size = max(found, key=lambda s: (s[2], -s[0]))   # largest; ties -> first
    if size % c["stride"]:
        return "FAIL", "section 0x%X is %d bytes, not a multiple of stride 0x%X" % (
            cid, size, c["stride"])
    if size // c["stride"] != c["count"]:
        return "FAIL", "section 0x%X holds %d records of 0x%X, expected %d" % (
            cid, size // c["stride"], c["stride"], c["count"])
    if sha256(bun[off:off + size]) != c["sha256"]:
        return "FAIL", "section 0x%X has the expected shape but different contents" % cid
    return "PASS", ""


def header_values():
    """name -> int for every plain `#define NAME 0x...` in nfsu2.h beside us."""
    try:
        with open(HEADER, encoding="utf-8", errors="replace") as f:
            text = f.read()
    except OSError:
        return None
    out = {}
    for m in re.finditer(r"^#define\s+(NFSU2_\w+)\s+(0x[0-9A-Fa-f]+|\d+)[uU]?\b", text, re.M):
        out[m.group(1)] = int(m.group(2), 0)
    return out


def check_header(hdr, c):
    if hdr is None:
        return "SKIP", "no nfsu2.h beside verify.py"
    want = int(c.get("va") or c.get("value") or c.get("id"), 16)
    got = hdr.get(c["name"])
    if got is None:
        return "FAIL", "nfsu2.h no longer defines %s" % c["name"]
    if got != want:
        return "FAIL", "nfsu2.h says 0x%08X, expected.json 0x%08X - regenerate" % (got, want)
    return "PASS", ""


# --------------------------------------------------------------------------
def main(argv):
    opts = parse_args(argv)
    try:
        with open(EXPECTED, encoding="utf-8") as f:
            exp = json.load(f)
    except (OSError, ValueError) as e:
        sys.stderr.write("verify.py: cannot load %s: %s\n" % (EXPECTED, e))
        return 2
    exe = read_file(opts["exe"], "exe")
    img = Image(exe)
    exe_sha = sha256(exe)
    pinned = exe_sha == exp["exe"]["sha256"]

    bun_path = opts["bun"]
    if opts["game_dir"]:
        bun_path = os.path.join(opts["game_dir"], "GLOBAL", "GLOBALB.BUN")
    elif not bun_path:
        guess = os.path.join(os.path.dirname(os.path.abspath(opts["exe"])),
                             "GLOBAL", "GLOBALB.BUN")
        bun_path = guess if os.path.exists(guess) else None
    bun = read_file(bun_path, "bundle") if bun_path else None
    secs = bun_sections(bun) if bun is not None else []
    hdr = header_values() if "header" in opts["only"] else None

    results = []
    for c in exp["checks"]:
        kind = c["kind"]
        if kind in opts["only"]:
            if kind in ("code", "data", "string"):
                st, why = check_bytes(img, c)
            elif kind == "hash":
                st, why = check_hash(c)
            else:
                st, why = check_bun(bun, secs, c)
            results.append({"name": c["name"], "kind": kind, "status": st, "detail": why})
        if "header" in opts["only"]:
            st, why = check_header(hdr, c)
            results.append({"name": c["name"], "kind": "header", "status": st, "detail": why})

    tally = {}
    for r in results:
        t = tally.setdefault(r["kind"], {"PASS": 0, "FAIL": 0, "WARN": 0, "SKIP": 0})
        t[r["status"]] += 1
    nfail = sum(t["FAIL"] for t in tally.values())
    code = 3 if not pinned else (1 if nfail else 0)

    if opts["json"]:
        json.dump({"exe": {"path": opts["exe"], "sha256": exe_sha, "pinned": pinned},
                   "bun": {"path": bun_path,
                           "sha256": sha256(bun) if bun is not None else None,
                           "pinned": (sha256(bun) == exp["bun"]["sha256"])
                           if bun is not None else None},
                   "summary": tally, "results": results, "exit": code},
                  sys.stdout, indent=1)
        sys.stdout.write("\n")
        return code

    out = sys.stdout.write
    if not opts["quiet"]:
        out("exe   %s\n      SHA-256 %s - %s\n" % (opts["exe"], exe_sha,
            "the pinned build" if pinned else "NOT the pinned build (%s)" % exp["exe"]["sha256"]))
        if bun is None:
            out("bun   none given - bundle checks skipped\n")
        else:
            out("bun   %s - %s\n" % (bun_path, "the shipped bundle" if sha256(bun) ==
                                    exp["bun"]["sha256"] else "differs from the shipped one"))
        out("\n%-8s %6s %6s %6s %6s\n" % ("kind", "pass", "FAIL", "warn", "skip"))
        for k in KINDS:
            if k in tally:
                t = tally[k]
                out("%-8s %6d %6d %6d %6d\n" % (k, t["PASS"], t["FAIL"], t["WARN"], t["SKIP"]))
        out("\n")
    for r in results:
        if r["status"] == "FAIL" or (r["status"] == "WARN" and not opts["quiet"]):
            out("%-4s %-7s %-44s %s\n" % (r["status"], r["kind"], r["name"], r["detail"]))
    held = sum(1 for r in results if r["status"] in ("PASS", "WARN"))
    ran = sum(1 for r in results if r["status"] != "SKIP")
    if pinned:
        out("%s: %d of %d checks pass\n" % ("PASS" if not nfail else "FAIL", ran - nfail, ran))
    else:
        out("DIFFERENT BUILD: %d of %d checks still hold on it; the FAIL lines above are "
            "the entries that do not\n" % (held, ran))
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

"""Supplemental desk checks for the 2026-12-18 Section 9 addendum."""

import re
from itertools import product
from struct import unpack_from

from recompute import ROOT, crc32c


def frame_sizes():
    ps = (ROOT / "docs/PS.md").read_text()
    # Little-endian layouts transcribed from the normative opcode tables.
    route = 1 + 1 + 2 + 2 + 4 + 2 + 2 + 1
    records = {0: 6 + 4 + 2 + 4 + 8 * 2, 1: 32 + 2 + 12,
               2: 6 + 1 + 1 + 3 * 2, 3: 6 + 1 + 1 + 6}
    caps = {0: 3 + 6 + 8 + 8 + 2, 1: 3 + 2 + 1 + 4 + 2 + 2 + 1,
            2: 3 + 2 + 4 + 4 + 1, 3: 3 + 2 + 2, 4: 3 + 2, 5: 3 + 2 + 4}
    fixed = {
        0x01: (16, 16 + 8 + 3), 0x02: (16 + 8 + 1, 16 + 8 + 1),
        0x03: (16 + 2, 16 + 8 + 1 + 4 + 1 + 1 + 2 + 1),
        0x05: (0, 1 + 1 + 2 + 4 + 2 + 2 + 3 * 4),
        0x06: (4, 0), 0x07: (1, 0), 0x08: (1 + 16, 0),
        0x11: (4, 4), 0x13: (4 + 4 + route, 4),
        0x30: (1, 0), 0x50: (2, 2 + 4), 0x70: (1 + 1 + 2 + 1, 0),
    }
    service = {
        0x31: {0: (4, 9), 1: (11, None), 2: (7, 9), 3: (None, 9),
               4: (9, 5), 5: (5, 9)},
        0x40: {0: (5, 9), 1: (None, 9), 2: (9, 5), 3: (5, 9)},
        0x60: {0: (7, 9), 1: (None, 9), 2: (5, 5), 3: (5, 9), 4: (5, 5)},
    }
    pattern = r"decoded \((\d+) bytes\):\n((?:[0-9a-f]{2}[ \n])+)"
    count = 0
    discrepancies = []
    for size, data in re.findall(pattern, ps.split("## Appendix A - ")[1], re.I):
        major, minor, op, flags, src, dst, status, reserved, tid, n, session = (
            unpack_from("<8BIHQ", bytes.fromhex(data))
        )
        raw = bytes.fromhex(data)
        p = raw[22:-4]
        assert major == 1 and not reserved and flags in (0, 1) and tid
        assert (dst == 0) if flags else (src == 0 and status == 0)
        assert (session == 0) == (op in (1, 2, 8))
        assert n == len(p) == int(size) - 26
        assert crc32c(raw[:-4]) == int.from_bytes(raw[-4:], "little")
        if status:
            assert not n and flags
        elif op in fixed:
            assert n == fixed[op][flags], (hex(op), n)
        elif op in service:
            expected = {0x7E: (5, 7), 0x7F: (5, 1), **service[op]}[p[0]][flags]
            assert n == expected if expected is not None else 10 <= n <= 192
        elif op == 0x04:
            if not flags:
                assert n == 3
            elif p[0] == 6:
                assert minor == 1 and n == 3 + 5 + p[7] and 1 <= p[7] <= 32
            else:
                if n != caps[p[0]]:
                    discrepancies.append(f"CAPS kind {p[0]}: vector {n}, schema {caps[p[0]]}")
        elif op == 0x10:
            assert n == (4 if flags else 5 + route * p[4])
        elif op == 0x12:
            # INPUT record kinds are not tagged on the PS wire; the route supplies them.
            sizes = (5,) if flags else tuple(set(records.values()))
            assert n - 5 in {sum(s) for s in product(sizes, repeat=p[4])}
        elif op == 0x20:
            assert n == (1 + 19 * p[0] if flags else 4)
        elif op == 0x41:
            assert n == (5 if flags else 4 + p[0])
        else:
            raise AssertionError(f"unchecked opcode {op:#x}")
        count += 1
    assert count == 99
    print(f"PS Appendix A: {count} frames checked against opcode/service lengths")
    for discrepancy in discrepancies:
        print(f"DISCREPANCY: {discrepancy}")


def bounds():
    wire = lambda payload: 28 + payload
    exchange = lambda req, rsp, timeout: (
        (wire(req) + wire(rsp)) * 1.25 + 125, wire(req) * 1.25 + timeout + 25
    )
    inp = exchange(189, 25, 200)
    for name, args in {
        "FEEDBACK_POLL": (4, 20, 200), "STATUS": (0, 24, 200),
        "READ": (11, 192, 400), "WRITE": (192, 9, 200), "CAPS-6": (3, 40, 300),
    }.items():
        worst = max(a + b for a, b in product(inp, exchange(*args)))
        assert worst < 1000
        print(f"PS INPUT + {name}: worst {worst:.2f} us, slack {1000 - worst:.2f} us")
    print(f"PS ENUMERATE: {wire(17) * 1.25 + 120 + 25:.2f} us per query")
    state = 12 + 6 + 4 * (5 + 46 - 6)
    print(f"HLP normal back-to-back maximum STATE: {2 * state + 20} us vs 300 us")
    print(f"HLP raw local 50 ms timer: {50/1.01:.3f}..{50/.99 + 1:.3f} ms vs 50..51.5 ms")
    print(f"HLP local delay to enforce real 50 ms minimum: {50*1.01:.3f} ms; "
          f"latest with 1 ms check: {50*1.01/.99 + 1:.3f} ms")
    print(f"Per-port PS sample sequence at 1 kHz: {(2**32-1)/1000/86400:.3f} d; "
          f"HLP binding reuse after {2**16} changes (no change rate specified)")
    print(f"Hub nominal input at 10.8 V: {23.5515/.9/10.8:.3f} A; "
          f"3 A limits input there to {10.8*3:.1f} W")
    emmc = 2 * 256 * 2**20 + (2 * 2 + 1 + 2) * 2**30
    print(f"eMMC partition sum: {emmc} bytes; excess versus decimal 8 GB: {emmc - 8*10**9}")
    print(f"Xbox serialization lower bound: {40*8*3/10} us; "
          f"minimum nominal refresh work fraction {40*8*3/10/200:.0%}")
    print(f"Adapter console-side allocation: {sum((60, 20, 20, 1, 10, 10, 10))} mA "
          f"at 3.3 V; four Xbox MCUs alone {4*60} mA at 3.3 V across separate domains")
    fram = lambda n: (4 + n) * 8 / 37.5
    print(f"FRAM 32/128/512 byte transfers: {fram(32):.2f}/{fram(128):.2f}/{fram(512):.2f} us; "
          f"contended totals {6*fram(32):.2f}/{4*fram(512)+2*fram(128):.2f} us")
    load = 1 / (2/120 + 1/1120)
    print(f"Candidate 2x120 ohm: {load:.2f} ohm with nominal bias only; "
          "receiver load and tolerances not included")


def hlp_offsets():
    text = (ROOT / "docs/HLP.md").read_text().split("## Appendix A")[0]
    widths = {"u8": 1, "u16": 2, "u32": 4, "i16": 2, "bytes": 1}
    tables = re.findall(r"^\| Offset[^\n]*\n\|[-|]+\|\n((?:\|[^\n]*\n)+)", text, re.M)
    assert len(tables) == 12
    for table in tables:
        end = 0
        for line in table.splitlines():
            offset, field_type, name = (part.strip() for part in line.split("|")[1:4])
            if re.fullmatch(r"\d+", offset):
                assert int(offset) == end, (name, offset, end)
                sized = re.fullmatch(r"([a-z0-9]+)(?:\[(\d+)\])?", field_type)
                if sized and sized[1] in widths and not (field_type == "bytes" and not sized[2]):
                    end += widths[sized[1]] * int(sized[2] or 1)
            else:
                # Variable-length continuation in framing or READ_NETWORK_STATE.
                assert offset in ("8+n", "9+6r", "10+6r", "10+6r+3k")
    print(f"HLP: fixed prefixes checked in {len(tables)} offset tables")


if __name__ == "__main__":
    frame_sizes()
    hlp_offsets()
    bounds()

"""Reproduce the REVIEW-002 numerical checks (standard-library Python 3)."""

import re
from pathlib import Path
from struct import pack, unpack_from


ROOT = Path(__file__).resolve().parents[3]


def crc32c(data):
    # MSB-first Castagnoli polynomial; reflect each byte and the final remainder.
    def reverse(value, width):
        return int(f"{value:0{width}b}"[::-1], 2)

    r = 0xFFFFFFFF
    for byte in data:
        r ^= reverse(byte, 8) << 24
        for _ in range(8):
            r = ((r << 1) ^ (0x1EDC6F41 if r & 0x80000000 else 0)) & 0xFFFFFFFF
    return reverse(r, 32) ^ 0xFFFFFFFF


def cobs(data):
    encoded = bytearray()
    blocks = data.split(b"\0")
    for i, block in enumerate(blocks):
        while len(block) >= 254:
            encoded.extend(b"\xff" + block[:254])
            block = block[254:]
            if not block and i == len(blocks) - 1:
                return bytes(encoded)
        encoded.extend(bytes([len(block) + 1]) + block)
    return bytes(encoded)


def p(fmt, *fields):
    return pack("<" + fmt, *fields)


def hlp_vectors():
    # HELLO payload 28 bytes since the REVIEW-002 correction cycle (epochs, RR-002-06).
    def hello(role, sw, ps, hardware, epoch, peer_epoch):
        return p("4B4H2BIBBII", role, 1, 0, 0, *sw, 256, *ps, hardware, 0, 0,
                 epoch, peer_epoch)

    active = p("4BI", 2, 1, 0, 4, 17)
    inputs = [
        (0, 0, 0, b""),
        (1, 0, 0, hello(0, (1, 0, 0), (0, 0), 0, 0xA1B2C3D4, 0)),
        (1, 0, 16, hello(1, (1, 2, 3), (1, 1), 0x20001, 0x5E6F7081, 0xA1B2C3D4)),
        (0x10, 5, 0, p("BBIBBHBIIH8h", 1, 0, 1000000, 0, 1, 3, 0, 65535, 5,
                       15, 1000, -1000, 0, 0, 0, 0, 0, 0)),
        (0x10, 6, 0, p("BBIBBHB", 1, 0, 2000000, 2, 0, 7, 255)),
        (0x11, 4, 0, p("BBHBBHHIHHBBB", 0, 0, 3, 0, 0, 0x45E, 0x28E, 65535,
                       63, 0, 1, 0, 4) + b"AB12"),
        (0x20, 7, 0, p("HBBB", 1, 2, 0, 2)),
        (0x21, 9, 0, p("H4B", 1, 2, 1, 0, 0)),
        (0x21, 10, 0, p("H4B", 1, 2, 0, 0, 0)),
        (0x20, 8, 0, p("H6BHHIHHB", 2, 4, 0, 2, 1, 0, 0, 1, 1, 65535, 15, 0, 0)),
        (2, 11, 0, active + p("4H", 3, 0, 7, 0)),
        (2, 9, 0, p("4B", 3, 0, 0, 0)),
        (0x30, 12, 0, b"\0" + active),
        (0x40, 13, 0, p("I3B4H2x", 17, 0, 0, 0, 100, 0x8000, 0x4000, 0)),
        (0x41, 14, 0, p("2B", 0, 5)),
    ]
    appendix = (ROOT / "docs/HLP.md").read_text().split("## Appendix A - ")[1]
    vectors = re.findall(r"\*\*V(\d+)\*\*.*?(\d+) bytes, CRC `0x([0-9A-F]+)`"
                         r".*?```text\n([0-9A-F\s]+)```", appendix, flags=re.S)
    assert len(vectors) == len(inputs) == 15
    for index, ((number, size, check, hex_bytes), (kind, seq, next_len, body)) in enumerate(
        zip(vectors, inputs), 1
    ):
        msg = p("2B3H", 0x5A, kind, seq, len(body), next_len) + body
        crc = crc32c(msg)
        msg += p("I", crc)
        assert int(number) == index and len(msg) == int(size)
        assert crc == int(check, 16) and msg == bytes.fromhex(hex_bytes), number
        print(f"HLP V{number}: {size} bytes, CRC {crc:08X}")


def ps_vectors():
    text = (ROOT / "docs/PS.md").read_text()
    sections = [text.split("### PS-VECTOR-001")[1].split("## 3.")[0],
                text.split("## Appendix A - ")[1]]
    decoded = encoded = minor1 = 0
    for section in sections:
        matches = re.findall(r"\((\d+) bytes\):\n((?:[0-9a-f]{2}[ \n])+)", section)
        assert len(matches) % 2 == 0
        for (raw_size, raw_hex), (wire_size, wire_hex) in zip(matches[::2], matches[1::2]):
            raw, wire = bytes.fromhex(raw_hex), bytes.fromhex(wire_hex)
            assert (len(raw), len(wire)) == (int(raw_size), int(wire_size))
            assert raw[0] == 1 and raw[1] in (0, 1)
            payload = raw[22:-4]
            assert len(payload) == unpack_from("<H", raw, 12)[0] <= 192
            assert crc32c(raw[:-4]) == unpack_from("<I", raw, len(raw) - 4)[0]
            assert cobs(raw) + b"\0" == wire
            if raw[2] == 4 and not raw[6]:  # CAPS, excluding error responses
                if raw[1] == 0:  # minor 0 never answers kind 6 with OK
                    assert payload[0] <= 5 or not raw[3] & 1
                else:  # minor 1 since the REVIEW-002 correction cycle (RR-002-10)
                    assert payload[0] == 6 and unpack_from("<H", payload, 1)[0] <= 1023
                    if raw[3] & 1:
                        subject, ident, item, length = unpack_from("<BHBB", payload, 3)
                        assert 1 <= length <= 32 and len(payload) == 8 + length
                        payload[8:].decode("utf-8")
                    minor1 += 1
            decoded += 1
            encoded += 1
    assert decoded > 70 and minor1 == 2
    print(f"PS: {decoded} decoded vectors ({minor1} minor-1 CAPS kind 6 frames) and "
          f"{encoded} COBS vectors verified")


def budgets():
    def wire(payload):
        return len(cobs(bytes(22 + payload + 4))) + 1

    state, msg, route = 12 + 6 + 4 * (5 + 46 - 6), 12 + 256, 12 + 4 + 2 + 4 * 15
    caps_min, caps_max = 3 + 5 + 1, 3 + 5 + 32
    assert (state, msg, route, caps_min, caps_max) == (198, 268, 78, 9, 40)
    diag_reply = 12 + 6 + 14 * 4  # READ_LINK_DIAGNOSTICS, fourteen counters
    assert diag_reply <= route
    print(f"HLP us @ 8 MHz: state={state}, max={msg}, HELLO={12 + 28}; transfer time "
          f"normal={route + state}, management={2 * msg}; READ_NETWORK_STATE reply="
          f"{12 + 6 + 10 + 4 * 6 + 31 * 3 + 1}; READ_LINK_DIAGNOSTICS reply={diag_reply}")
    print(f"HLP defined service maximum: {12 + 6 + 192} bytes each way; "
          f"remaining hub-processing budget 700/400 us; gap+overhead budget "
          f"{300 - (route + state)}/{600 - 2 * msg} us (gap at least 20 us)")
    print(f"HLP real-time loss: {50 * 1.01 + 1:.1f} ms latest; AP-loss neutral at adapter "
          f"{50 * 1.01 + 1 + 2:.1f} ms")
    print(f"PS CAPS kind 6: {caps_min}..{caps_max} payload, {wire(caps_min)}.."
          f"{wire(caps_max)} wire bytes, {100 + wire(caps_max) * 1.25 + 25} us minimum timeout")
    for op, req, rsp, timeout in [
        ("INPUT (4 pressure)", 189, 25, 200), ("INPUT (4 pad)", 133, 25, 200),
        ("INPUT (2 pad)", 69, 15, 200), ("FEEDBACK_POLL", 4, 20, 200),
        ("STATUS", 0, 24, 200), ("ROUTES", 65, 4, 200), ("ROUTES_AMEND", 23, 4, 200),
        ("HELLO", 18, 34, 300), ("WRITE", 192, 9, 200), ("READ", 11, 192, 400),
        ("CAPS kind 6 (Short class)", 3, 40, 300),
    ]:
        success = (wire(req) + wire(rsp)) * 1.25 + 100 + 25
        expired = wire(req) * 1.25 + timeout + 25
        print(f"PS {op}: {wire(req)}/{wire(rsp)} bytes; success {success} us; timeout {expired} us")
    print(f"Clocks: divisor {150/128:.6f}; relative crystal error {(1.0001/.9999-1)*1e6:.3f} ppm; "
          f"lease+neutral slow {(100+1)/.99:.3f} ms; fast guard {110/1.01:.3f} ms; "
          f"fast drain guard {2/1.01:.3f} ms; slow 50 ms timer {50/.99:.3f} ms if +/-1%")
    print(f"Counters: AP timestamp {2**32/60e6:.3f} min; HLP sequence at 1 kHz "
          f"{2**16/1000:.3f} s, half range {2**15/1000:.3f} s; command IDs at 1 kHz "
          f"{65535/1000:.3f} s; PS txn at 2000/s {(2**32-1)/2000/86400:.3f} days")
    rail = 4 * 5 * .5 + .45 * 5.2 / .75 + 5 * 1.4 + (5 * .25 + 3.3 * .055) + 2
    print(f"Power: {rail:.4f} W rail; {rail/.9:.4f} W input, {rail/.9/12:.4f} A, "
          f"{100*rail/.9/36:.2f}% share")
    gpio, dma, uarts = sum((3, 4, 1, 2, 1, 2, 2)), sum((2, 2, 2)), 2
    print(f"NC: GPIO {gpio}/30 ({gpio/30:.0%}), DMA {dma}/16 ({dma/16:.1%}), UART {uarts}/2")
    loop = 2 * 5 * .095 / 2 + .2
    print(f"Bus: load {100/2} ohm before receivers/bias; bias "
          f"{5.2*.98*50/1170:.3f} V unloaded; far-end supply "
          f"{5.2*.98-.45*loop:.3f} V; load {11*20+70+4.4:.1f} mA")
    for console, channels, extra, available, pio, dma_used in [
        ("NES", 2*3, 0, 30, 2, 4), ("SNES", 3+5, 0, 30, 3, 4),
        ("MD", 7+7+1, 0, 48, 3, 4), ("Saturn", 2*7, 0, 48, 3, 4),
        ("N64", 4*2, 7, 48, 4, 6), ("GC", 4*2, 0, 30, 4, 4),
        ("DC", 4*4, 7, 48, 4, 10), ("PS", 2*5, 0, 30, 2, 4),
        ("PS2", 3*5, 0, 48, 3, 4),
    ]:
        total = channels + 10 + extra
        assert max(total / available, pio / 12, dma_used / 16) <= .7
        print(f"{console}: GPIO {total}/{available} ({total/available:.1%}), "
              f"PIO {pio}/12, DMA {dma_used}/16")
    for role, gpio_used, dma_used in [("gateway", 3+1+1+2+2+1+6, 6), ("leaf", 4+1+1, 2)]:
        print(f"Xbox {role}: GPIO {gpio_used}/30, PIO 0/12, DMA {dma_used}/16, USB 1/1; "
              "three leaf updates serialize in at least 96 us at 10 MHz")
    for kib in (32, 128):
        size = kib * 1024
        chunks = (size + 182) // 183
        print(f"PS accessory {kib} KiB: {chunks} chunks, {chunks*448.75/1000:.2f} ms "
              f"at full-chunk exchange time; {chunks*4} ms at 4 ms cadence")


if __name__ == "__main__":
    assert crc32c(b"123456789") == 0xE3069283
    for data, encoded in [
        (b"", b"\1"), (b"\0", b"\1\1"), (b"\x11\0\x22", b"\2\x11\2\x22"),
        (b"\1" * 254, b"\xff" + b"\1" * 254),
        (b"\1" * 255, b"\xff" + b"\1" * 254 + b"\2\1"),
        (b"\0" + b"\1" * 254, b"\1\xff" + b"\1" * 254),
    ]:
        assert cobs(data) == encoded
    hlp_vectors()
    ps_vectors()
    budgets()

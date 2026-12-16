# Hub Link Protocol Specification

| Control field | Value |
|---|---|
| Document ID | RPN-HLP |
| Revision | 0.3 |
| Status | Draft for review; rules established, message layouts proposed |
| Date | 2026-12-16 |
| Link protocol version | 1.0 |
| Companion documents | [RPN-SRS](SRS.md), [RPN-ICD](ICD.md), [RPN-SAD](SAD.md), [RPN-PS](PS.md), [RPN-AFS](AFS.md) |

| Revision | Change history |
|---|---|
| 0.3 (2026-12-12) | First issue as a skeleton (`SAD-LINK-010`): scope, roles, physical-layer mapping, frame and transaction requirements, link states, message catalogue by category, timing, diagnostics, verification mapping and the register of open items `HLP-OPEN-001..020`. No frame layout, message code, field layout or timing value is defined yet. |
| 0.3 (2026-12-16) | Project owner decisions on `HLP-OPEN-001..019`: link version 1.0 and negotiation, PS encoding conventions, 256-byte payload and one outstanding command, PL022 SPI slave in mode 3 at 8 MHz, level DATA_READY, NC_RESET policy, UART as NC log, full-duplex transfers with one message per direction and a next-length announcement, 16-bit sequence numbers per direction, priority of controller state, command IDs with retry, stop-and-wait management, 10 ms heartbeat with 50 ms loss detection, reset-cause reporting, 0.3 ms link allocation, any subset of players per state, binding counter, link result codes. Frame and message layouts drafted (proposed, sections 4 and 7); `HLP-OPEN-020` (vectors) kept; `HLP-OPEN-021` (link allocation with management traffic) added. |

## 1. Purpose and interpretation

This document specifies the protocol of the **hub link**: the interface between the
hub's application processor (Raspberry Pi CM4, embedded Linux) and its network
controller (RP2350, the RPN Core's bus master). The hub link is the boundary between
the Controller Hub and the RPN Core (`SAD-054`, `SAD-063`, `SAD-LINK-001`).

| Owner | Owns |
|---|---|
| This document | Link framing, transactions, link states, messages, link timing and link diagnostics |
| [RPN-SRS](SRS.md) | Link requirements `SRS-LINK-001..007` and verification `SRS-V-017` |
| [RPN-SAD](SAD.md) | Hub allocation (`SAD-068`), fault response (`SAD-057`), the established link characteristics `SAD-LINK-010..016` |
| [RPN-ICD](ICD.md) | Electrical boundary `ICD-LINK-001` and its verification (`ICD-VER-032`, `ICD-VER-033`) |
| [RPN-PS](PS.md) | The bus protocol; records and service bodies reused on the link |

The link protocol is independent of RPN-PS: its version is separate from the PS wire
version, and a change to either never forces a change to the other (`SRS-LINK-001`).
Where the link carries data the PS already defines (input records, CAPS entries, service
request and response bodies), this document refers to the PS definition and never
redefines it.

Normative language and the F/D classification follow
[RPN-SRS section 1](SRS.md#1-purpose-and-interpretation). Identifiers `HLP-*` are never
reused.

**Statement status.** Every table row carries a status:

| Mark | Meaning |
|---|---|
| E | Established: an owner decision recorded here or in the SRS, SAD or ICD |
| P | Proposed: drafted in this document, to be confirmed by the project owner and by the link prototype (`SAD-PROTO-004`) |
| O | Open: listed in section 11 |

The rules of sections 2, 3, 5, 6 and 8 are established. The concrete byte layouts of
sections 4 and 7 (header, codes and payloads) are proposed.

Terms: **AP** is the application processor and **NC** the network controller, both as
defined in the SRS glossary.

## 2. HLP-PROFILE: scope and conventions

| Item | Statement | Status |
|---|---|---|
| Participants | Exactly two endpoints, the AP and the NC, point to point on the hub board | E (`ICD-LINK-001`) |
| Transfer initiator | The AP, as SPI master, starts every transfer; the NC requests one with DATA_READY | E (`SAD-PRP-003` adopted) |
| Authority for peripherals and intent | AP: devices, controller state, player assignment, route intent, approvals, user data | E (`SAD-068`) |
| Authority for live network state | NC: owner, armed state, generation, installed routes, roster, automatic selection, lease | E (`SAD-068`) |
| Safety | The NC enforces every ownership and safety rule of `SAD-OWN-001` whatever the AP sends; no link message can bypass them | E (`SAD-068`, SAD section 10) |
| Version | Major and minor, one u8 each; this document is version **1.0**. Both endpoints require the same major and use the highest minor both support; a new minor only adds optional, negotiated content and never reinterprets a field | E |
| Encoding | As `PS-PROFILE`: little-endian, fixed-width integers (`u8/u16/u32`, `i16`), byte strings without terminator, reserved fields and bits sent zero and rejected if nonzero, no implicit padding, trailing bytes are errors | E |
| Payload maximum | 256 bytes per message | E |
| Outstanding commands | One at a time (section 5) | E |

## 3. HLP-PHY: use of the physical layer

The electrical boundary is `ICD-LINK-001`.

| Signal | Protocol use | Status |
|---|---|---|
| SCK, MOSI, MISO, CS | AP master, NC slave on its hardware PL022 SPI controller in SPI mode 3 (CPOL 1, CPHA 1), 8-bit words, 8 MHz, receive and transmit by DMA. Chip select stays asserted for a whole transfer: one transfer is one chip-select assertion | E |
| DATA_READY (NC to AP) | Level signal: asserted while the NC holds a message not yet delivered to the AP; released when the transfer that delivers its last pending message ends. The AP starts a transfer whenever it sees DATA_READY asserted | E |
| NC_RESET (AP to NC) | Asserted by the AP only (a) when the NC is lost (section 6) and no renegotiation succeeds within 1 s, or (b) on a user request from the UI while no owner is armed. There is no soft-reset command on the link | E |
| UART (NC TX to AP RX; AP TX reserved) | The NC's debug log stream, recorded in the AP's logs; not part of this protocol and never required for operation | E |

| ID | Class | Requirement | Status |
|---|---|---|---|
| HLP-PHY-001 | D | The AP shall leave at least 20 us between the end of one transfer (CS deasserted) and the start of the next, so the NC can rearm its DMA. | P |
| HLP-PHY-002 | D | The NC shall prepare its transmit DMA before the next transfer can start, so the first byte it clocks out is a valid header byte or the sync byte of an IDLE message. | E |
| HLP-PHY-003 | D | The NC shall detect the end of a transfer from the CS rising edge and determine how many bytes it received and sent. | E; detection method P (GPIO interrupt on the CS pin) |

## 4. HLP-FRAME: transfer and message structure

A **transfer** is one chip-select assertion. In each transfer the AP sends at most one
message on MOSI and the NC sends at most one message on MISO, at the same time (full
duplex). A direction with nothing to send carries an IDLE message. Bytes after the end
of a message, up to the end of the transfer, are padding: sent as 0x00 and ignored.

**Message format (proposed):**

| Offset | Type | Field |
|---|---|---|
| 0 | u8 | sync: 0x5A |
| 1 | u8 | type (section 7) |
| 2 | u16 | seq: sequence number of this direction |
| 4 | u16 | length: payload length n, 0..256 |
| 6 | u16 | next_length: payload length of the sender's next pending message, 0 if none |
| 8 | bytes[n] | payload |
| 8+n | u32 | crc: CRC-32C (`PS-FRAME`) of bytes 0..7+n |

The header and check take 12 bytes, so a message takes 12 + n bytes: at most 268 bytes,
0.268 ms at 8 MHz.

| ID | Class | Requirement | Status |
|---|---|---|---|
| HLP-FRM-001 | D | A message whose sync, type, length, sequence number or CRC is invalid shall be discarded without any partial effect and counted (section 9) (`SRS-LINK-004`). | E |
| HLP-FRM-002 | D | IDLE is type 0x00 with length 0 and a valid CRC; every other type has a non-empty payload. A transfer whose first byte in a direction is not 0x5A carries no message in that direction (for example an NC that is not ready). | P |
| HLP-FRM-003 | D | All link buffers shall be statically bounded on the NC (`AFS-004`); the NC shall never wait on the link in its bus-timing paths (`SRS-LINK-007`). | E |
| HLP-FRM-004 | F | **Transfer sizing.** The AP shall size every transfer to at least 12 bytes plus the larger of its own message's payload and the NC's last announced `next_length`. The NC shall send in a transfer only a message whose length it announced in an earlier header (or an IDLE carrying the announcement). A message cut short by a too-short transfer is not delivered; the sender sends it again, with the same sequence number, in a later transfer. | E (one message per direction with announcement); layout P |
| HLP-FRM-005 | D | After DATA_READY rises with no announcement yet received, the AP starts a short transfer (12 bytes plus its own message, if any) to read the announcement, then a transfer sized for the NC's message. | E |

**Sequence numbers.** Each direction keeps a 16-bit counter. The sender starts at 0 with
its HELLO after it starts and increments it for every message except IDLE, which
repeats the last value. The receiver takes the sequence number of a valid HELLO as its
reference and then accepts a message only if `(seq - last_accepted) mod 65536` is 1 to
32767; any other value is a duplicate or old message, discarded and counted. A
difference above 1 is a gap, counted (section 9). Controller states older than the newest
received are therefore never applied. (E)

## 5. HLP-TRANSACTION: transfer model

| ID | Class | Requirement | Status |
|---|---|---|---|
| HLP-TRN-001 | F | The AP shall start a transfer promptly when a new complete controller state is ready, when it has a command or heartbeat to send, and when DATA_READY is asserted; it shall not poll periodically without cause (`SRS-LINK-002`, `SAD-LINK-013`). | E |
| HLP-TRN-002 | F | A pending STATE message shall go in the AP's next transfer, ahead of every other pending AP message. Management data is carried in chunks of at most 256 bytes, so a state waits behind at most one maximum-size transfer (section 8). | E |
| HLP-TRN-003 | F | STATE messages are never acknowledged or retried: each carries complete states, so the next message repairs a lost one (`SAD-LINK-012`). | E |
| HLP-TRN-004 | D | **Commands.** Each COMMAND carries a 16-bit command ID chosen by the AP, new for every new command; the REPLY echoes it. At most one command is outstanding. If no REPLY arrives within 50 ms the AP sends the identical command again with the same command ID (and a new sequence number), at most 3 times, then reports the command as failed. The NC keeps the REPLY of the last command ID and sends it again for a repeated ID without executing the command again. A command that takes longer than 50 ms is answered IN_PROGRESS, which restarts the AP's 50 ms timer without counting as a retry; the final REPLY follows. | E |
| HLP-TRN-005 | D | **Flow control.** Management data moves stop-and-wait: one chunk per command, each chunk acknowledged by its REPLY before the next is sent; the NC answers BUSY when it cannot accept a chunk, and the AP retries after the 50 ms timer. | E |
| HLP-TRN-006 | D | A command repeated after an AP restart is a new command (new command ID); the NC's cached reply belongs to the previous link session only. | P |

## 6. HLP-STATE: link states, start-up and loss

```text
              power-on / reset of this endpoint
                          |
                          v
     +----------->  LINK_DOWN  -- HELLO received ----------> NEGOTIATING
     |                                                           |
     |                        common major version               |
     |                 UP  <-------------------------------------+
     |                 |          no common major version
     |                 |          -> INCOMPATIBLE (report, accept nothing else)
     |                 |
     |   no valid message from the peer for 50 ms
     +---  LOST  <-----+
```

| ID | Class | Requirement | Status |
|---|---|---|---|
| HLP-STA-001 | F | After either endpoint starts, it sends HELLO before any other message; without a common major version neither endpoint accepts controller state or commands, and each reports the mismatch (`SRS-LINK-001`, `SAD-LINK-011`). An endpoint that receives a HELLO while UP treats it as a restart of the peer and renegotiates. | E |
| HLP-STA-002 | F | On entering UP after an AP restart, the AP shall read the NC's live network state (READ_NETWORK_STATE) and adopt it; it shall change that state only by new requests (`SAD-068`). | E |
| HLP-STA-003 | F | **Heartbeat.** Every valid message counts as a heartbeat. An endpoint that has sent nothing for 10 ms sends HEARTBEAT; the AP starts a transfer at least every 10 ms so the NC can send. An endpoint that receives no valid message from its peer for 50 ms declares the peer LOST and reports it (`SRS-LINK-005`, `SAD-074`). | E |
| HLP-STA-004 | F | On loss of the AP, the NC applies `SAD-057`: it keeps the current owner armed, sends neutral records for every route, selects or arms no new owner, accepts no configuration change, and discards feedback events with a diagnostic. When the link returns to UP and fresh complete states arrive, routes resume in place without re-arming (`SRS-REL-003`). | E |
| HLP-STA-005 | F | On loss of the NC, the AP stops every feedback effect on physical devices and shows the fault (`SRS-LINK-005`, `SAD-FB-001`); it keeps sending HELLO, and asserts NC_RESET only under the rule of section 3. | E |
| HLP-STA-006 | D | The NC shall keep its link pins as inputs until its link endpoint is initialised, so a booting NC never starts or corrupts a transfer (`ICD-LINK-001`). | E |
| HLP-STA-007 | D | An NC reset (by NC_RESET, watchdog, software or power) is seen by the AP as loss followed by a new HELLO; the NC passes through BOOT_GUARD on the bus (`SAD-OWN-001`) and reports its reset cause in HELLO. | E |

## 7. HLP-MSG: messages

All layouts in this section are proposed (P). Directions: AP to NC (A>N), NC to AP
(N>A).

| Type | Name | Direction | Category | Section |
|---|---|---|---|---|
| 0x00 | IDLE | Both | - | 4 |
| 0x01 | HELLO | Both | Version negotiation | 7.1 |
| 0x02 | HEARTBEAT | Both | Heartbeat | 7.6 |
| 0x10 | STATE | A>N | Controller state | 7.2 |
| 0x11 | DEVICE | A>N | Device connection | 7.3 |
| 0x20 | COMMAND | A>N | Configuration commands and management transfers | 7.4, 7.8 |
| 0x21 | REPLY | N>A | Replies | 7.4 |
| 0x30 | NOTIFY | N>A | Network status and diagnostics | 7.5 |
| 0x40 | FEEDBACK | N>A | Feedback | 7.7 |
| 0x41 | FEEDBACK_STOP | N>A | Feedback | 7.7 |

Other type values are reserved for a later minor or major version.

### 7.1 HELLO

Payload (20 bytes): `role:u8` (0 AP, 1 NC), `major:u8`, `min_minor:u8`, `max_minor:u8`,
`sw_major:u16`, `sw_minor:u16`, `sw_patch:u16`, `max_payload:u16` (256),
`ps_major:u8`, `ps_max_minor:u8`, `hardware_id:u32`, `reset_cause:u8`, `reserved:u8`.

The last four fields are meaningful from the NC only and sent zero by the AP:
`ps_major` and `ps_max_minor` give the PS wire versions the NC supports;
`hardware_id` is in the form of PS CAPS kind 2, for matching update files (`SAD-070`);
`reset_cause` is 0 power-on, 1 watchdog, 2 NC_RESET (RUN pin), 3 software reset,
255 unknown. Each endpoint selects the highest minor in both ranges.

### 7.2 HLP-DATA-STATE: STATE

Payload: `count:u8` (1..4), `reserved:u8`, `ap_time_us:u32` (the AP's monotonic clock
when the newest entry became complete, for `SRS-PERF-007`), then `count` entries in
ascending player order, each the complete current state of one player:

| Offset in entry | Type | Field |
|---|---|---|
| 0 | u8 | player (0..3) |
| 1 | u8 | flags: bit 0 device present |
| 2 | u16 | binding (section 7.3) |
| 4 | u8 | record_kind (`PS-DATA-INPUT`), or 0xFF when no device is present |
| 5 | bytes | record body: the bytes of the `PS-DATA-INPUT` record of that kind from offset 6 onwards (26 bytes pad, 40 pad with pressure, 8 pointer, 8 keyboard); absent when no device is present |

Any subset of players may be sent in one message. The NC fills in the record's port,
player and sample sequence when it builds the bus INPUT. A player whose flag bit 0 is
clear, or whose binding does not match the NC's current binding for that player, gets a
neutral record (`SAD-010`). The largest STATE (four pad-with-pressure entries) has a
186-byte payload and takes 0.198 ms.

| ID | Class | Requirement | Status |
|---|---|---|---|
| HLP-STS-001 | F | Every STATE entry carries the complete current state of its player, never individual control transitions (`SRS-LINK-002`). | E |
| HLP-STS-002 | F | The NC keeps the newest valid state per player and selects it at each 1 ms bus boundary; states arriving within one cycle are coalesced to the newest (`SAD-SCHED-001`). | E |
| HLP-STS-003 | F | Each player has a 16-bit binding counter, incremented by the AP at every bind, unbind or replacement of that player's device; the NC applies a state only if its binding equals the binding of the player's last DEVICE message. | E |

### 7.3 DEVICE

Payload: `player:u8`, `event:u8` (0 connected, 1 disconnected, 2 replaced), `binding:u16`,
`transport:u8` (0 USB, 1 Bluetooth Classic, 2 Bluetooth LE), `record_kind:u8`, `vid:u16`,
`pid:u16`, `supplied_buttons:u32`, `supplied_axes:u16`, `supplied_pressure:u16`,
`feedback_bits:u8`, `serial_length:u8` (0..32), `serial:bytes[serial_length]`.

Masks and `feedback_bits` use the assignments of PS CAPS kind 0. On `disconnected` the
masks, `vid`, `pid` and serial are zero and the player's records become neutral.

### 7.4 COMMAND and REPLY

COMMAND payload: `command_id:u16`, `command:u8`, `reserved:u8`, then the arguments.
REPLY payload: `command_id:u16`, `command:u8`, `result:u8`, `detail:u8`, `reserved:u8`,
then the result data.

| Code | Command | Arguments | Result data |
|---|---|---|---|
| 0x01 | READ_NETWORK_STATE | none | `owner:u8` (adapter address, 0 none), `armed:u8`, `automatic:u8`, `reserved:u8`, `generation:u32`, `route_count:u8`, routes of `port:u8, player:u8, peripheral_id:u16, mapping_id:u16`, `node_count:u8`, nodes of `address:u8, state:u8, activity:u8` (state as PS STATUS, 254 offline) |
| 0x02 | SELECT_OWNER | `address:u8` | none |
| 0x03 | RELEASE_OWNER | none | none |
| 0x04 | SET_ROUTES | `count:u8`, routes of `port:u8, player:u8, peripheral_id:u16, mapping_id:u16, source_buttons:u32, source_axes:u16, source_pressure:u16, approved:u8` | none; on VALIDATION, `detail` is the index of the first failing route |
| 0x05 | SET_AUTO_SELECT | `enabled:u8` | none |
| 0x06 | SET_OPTION | `address:u8, port:u8, option:u16, value:u8` | none |
| 0x07 | ROSTER_ADD | none | `uid[16], address:u8` |
| 0x08 | ROSTER_DISCOVER | none | `found:u8` |
| 0x09 | ROSTER_REMOVE | `address:u8` | none |
| 0x0A | READ_CAPS | `address:u8, kind:u8, index:u16` | The PS CAPS response body |
| 0x0B | READ_STATUS | `address:u8` | The PS STATUS response body |
| 0x0C | READ_DIAGNOSTICS | `address:u8, counter:u16` | The PS DIAGNOSTICS response body |
| 0x10 | PROMPT | `address:u8`, PS PROMPT request body | none |
| 0x20 | NODE_SERVICE | `address:u8, opcode:u8`, PS request body (opcode MAINTENANCE, STORAGE, CONFIG or UPDATE) | The PS response body |
| 0x30 | NC_UPDATE | PS UPDATE request body, applied to the NC itself | The PS UPDATE response body |
| 0x31 | READ_LINK_DIAGNOSTICS | none | The counters of section 9, `u32` each, in table order |
| 0x32 | READ_NC_DIAGNOSTICS | `counter:u16` | `counter:u16, value:u32`, the NC's own counters in PS DIAGNOSTICS numbering |

The NC executes NODE_SERVICE, PROMPT and the READ commands as PS exchanges in the
management slot of `SAD-SCHED-001`, with every PS admission and state rule; it never
bypasses them for the link.

**Result codes** (link-specific set):

| Value | Name | Meaning |
|---|---|---|
| 0 | OK | Done |
| 1 | IN_PROGRESS | Accepted and running; the final REPLY follows (HLP-TRN-004) |
| 2 | BUSY | Cannot accept now; retry |
| 3 | INVALID | Malformed or out-of-range arguments |
| 4 | UNSUPPORTED | Unknown command or not supported by this version |
| 5 | STATE | Not allowed in the current network or link state (for example while an owner is armed, or while the AP was lost) |
| 6 | NOT_FOUND | No such node or item |
| 7 | VALIDATION | Route intent rejected against adapter CAPS |
| 8 | NODE_STATUS | The node answered with a PS error; `detail` is its PS-STATUS value |
| 9 | NODE_TIMEOUT | The node did not answer within its PS retry rules |
| 10 | ENABLE_REQUIRED | A physical enable is missing (for example the recovery button for NC_UPDATE activation) |

### 7.5 NOTIFY

Payload: `event:u8`, then:

| Event | Data |
|---|---|
| 0 NETWORK_CHANGED | `owner:u8, armed:u8, automatic:u8, generation:u32` |
| 1 NODE_CHANGED | `address:u8, state:u8, activity:u8, fault:u16` |
| 2 ROSTER_CHANGED | none (the AP reads READ_NETWORK_STATE) |
| 3 NC_FAULT | `fault:u16` (PS STATUS fault values) |

The NC sends NOTIFY on every change, asserting DATA_READY; the AP reads details with
the READ commands.

### 7.6 HEARTBEAT

Payload (4 bytes). From the AP: `health:u8` (bit 0 input services running, bit 1 UI
running), three reserved bytes. From the NC: `owner:u8, armed:u8, automatic:u8`,
`reserved:u8`.

### 7.7 FEEDBACK and FEEDBACK_STOP

FEEDBACK payload: `generation:u32, port:u8, player:u8, kind:u8, duration_ms:u16,
value0:u16, value1:u16, value2:u16`, the fields of a `PS-SVC-FEEDBACK` event after
the NC has validated session, generation, port and player. The NC acknowledges the event
on the bus itself; the AP checks the current binding and drives the device (`SAD-FB-001`).
Events wait in a bounded NC queue that coalesces the newest state per player and kind;
overflow is counted.

FEEDBACK_STOP payload: `reason:u8` (0 revoke, 1 lease expiry, 2 owner change),
`players:u8` (bit mask); the AP stops every effect of those players at once.

### 7.8 Management transfers

| Operation | Carried by | Status |
|---|---|---|
| PROMPT to an adapter display | PROMPT | E (`SRS-NET-015`) |
| Accessory image import and export, live export (`SAD-036`) | NODE_SERVICE with STORAGE | E |
| Adapter configuration import and export | NODE_SERVICE with CONFIG | E |
| Adapter maintenance admission and release | NODE_SERVICE with MAINTENANCE | E |
| Adapter firmware update | NODE_SERVICE with UPDATE | E |
| NC firmware update (`SAD-070`); activation needs the recovery button | NC_UPDATE | E |
| Diagnostic snapshot for the USB drive | READ_STATUS, READ_DIAGNOSTICS, READ_NC_DIAGNOSTICS, READ_LINK_DIAGNOSTICS | E |
| Console names for the hub touchscreen (`SAD-045`) | READ_CAPS of PS CAPS kind 6 (PS wire minor 1) | E |

Each chunk is one COMMAND moving at most one PS chunk (183 bytes), within the 256-byte
payload (HLP-TRN-005).

## 8. HLP-TIMING

| Quantity | Value | Status |
|---|---|---|
| SPI clock | 8 MHz, 1 us per byte | E |
| Largest message | 268 bytes, 0.268 ms | E (from the 256-byte payload) |
| Largest STATE (four pad-with-pressure players) | 198 bytes, 0.198 ms | P (from the section 7.2 layout) |
| Gap between transfers | At least 20 us | P (HLP-PHY-001) |
| Heartbeat | Sent after 10 ms without another message | E |
| Loss detection | No valid message from the peer for 50 ms | E (`SAD-074`) |
| Command retry | 50 ms, at most 3 repeats | E |
| NC_RESET after NC loss | When no renegotiation succeeds within 1 s | E |
| Link allocation | At most 0.3 ms of the 1 ms hub-processing target of `SRS-PERF-004` (USB devices), from a complete state at the AP to its arrival at the NC; confirmed by measurement (`SAD-PROTO-004`) | E |
| Effect on the bus | Link activity never delays a bus input slot or bus response deadline (`SRS-LINK-007`) | E |

**Link allocation check.** Without management traffic, the largest STATE arrives within
about 0.2 ms of its transfer start, inside the 0.3 ms allocation. A STATE that becomes
ready just after a maximum-size management transfer has started waits up to 0.268 ms
plus the 20 us gap, then needs up to 0.198 ms: up to 0.49 ms, which exceeds the
allocation. The two owner decisions (256-byte management chunks and a 0.3 ms allocation)
cannot both hold while management traffic runs; `HLP-OPEN-021` records the options.

## 9. HLP-DIAG: link diagnostics

Each endpoint keeps these saturating `u32` counters, in this order, readable with
READ_LINK_DIAGNOSTICS and shown on the UI Network screen (`SAD-UI-001`):

| Index | Counter |
|---|---|
| 0 | Messages discarded for a CRC failure |
| 1 | Messages discarded for an invalid sync, type or length |
| 2 | Sequence gaps |
| 3 | Duplicate or old messages discarded |
| 4 | Version-negotiation failures |
| 5 | Peer losses (LOST entered) |
| 6 | Messages resent after a too-short transfer |
| 7 | Command retries (AP) or repeated command IDs served from the cache (NC) |
| 8 | BUSY replies |
| 9 | Coalesced or dropped feedback events |

## 10. Verification

| ID | Verifies | Method and acceptance evidence | SRS entry |
|---|---|---|---|
| HLP-V-001 | Sections 4 and 5, `SRS-LINK-002..004` | T/F: injected loss, duplication, reordering, truncation and corruption of each message type, each detected, counted and without partial effect; STATE never retried; commands applied exactly once under lost replies, including IN_PROGRESS and BUSY paths | SRS-V-017 |
| HLP-V-002 | Section 6, `SRS-LINK-001`, `SRS-LINK-005`, `SRS-REL-003` | T/F: negotiation with matching and mismatching versions; AP restart with an owner armed adopts the live state; loss of each endpoint detected within 50 ms; NC behaviour of HLP-STA-004; NC_RESET only under the section 3 rule; reset cause reported | SRS-V-016, SRS-V-017 |
| HLP-V-003 | Section 8, `SRS-LINK-007` | H: STATE latency distribution with and without management traffic; bus slots and response deadlines unaffected at maximum link traffic (`ICD-VER-032`, `ICD-VER-033`) | SRS-V-007, SRS-V-017 |
| HLP-V-004 | Section 7 | T: every message type and command exercised against a host simulation of the NC (`AFS-051`) and against the vectors of appendix A | SRS-V-017 |

## 11. Open items

| ID | Open item | Status |
|---|---|---|
| HLP-OPEN-001 to HLP-OPEN-019 | Decided on 2026-12-16; see the change history and sections 2 to 9 | Closed |
| HLP-OPEN-020 | Message vectors (appendix A), to be produced after the project owner confirms the proposed layouts of sections 4 and 7 | Open |
| HLP-OPEN-021 | Link allocation while management traffic runs (section 8). Options: smaller management chunks while an owner is armed (for example 64-byte payloads keep the worst case near 0.29 ms), a higher SPI clock (at most 12.5 MHz for the PL022 slave), or an allocation that excludes management waiting | Open |

## Appendix A - HLP-VECTORS: message vectors

To be produced once the proposed layouts are confirmed (`HLP-OPEN-020`), in the form of
`PS-VECTORS`: for each message type, the field values, the encoded bytes and the CRC,
recomputed independently of the text.

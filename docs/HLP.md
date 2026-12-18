# Hub Link Protocol Specification

| Control field | Value |
|---|---|
| Document ID | RPN-HLP |
| Revision | 0.3 |
| Status | Draft for review |
| Date | 2026-12-18 |
| Link protocol version | 1.0 |
| Companion documents | [RPN-SRS](SRS.md), [RPN-ICD](ICD.md), [RPN-SAD](SAD.md), [RPN-PS](PS.md), [RPN-AFS](AFS.md) |

| Revision | Change history |
|---|---|
| 0.3 (2026-12-12) | First issue as a skeleton (`SAD-LINK-010`): scope, roles, physical-layer mapping, frame and transaction requirements, link states, message catalogue by category, timing, diagnostics, verification mapping and the register of open items `HLP-OPEN-001..020`. No frame layout, message code, field layout or timing value is defined yet. |
| 0.3 (2026-12-16) | Project owner decisions on `HLP-OPEN-001..019`: link version 1.0 and negotiation, PS encoding conventions, 256-byte payload and one outstanding command, PL022 SPI slave in mode 3 at 8 MHz, level DATA_READY, NC_RESET policy, UART as NC log, full-duplex transfers with one message per direction and a next-length announcement, 16-bit sequence numbers per direction, priority of controller state, command IDs with retry, stop-and-wait management, 10 ms heartbeat with 50 ms loss detection, reset-cause reporting, 0.3 ms link allocation, any subset of players per state, binding counter, link result codes. Frame and message layouts drafted (proposed, sections 4 and 7); `HLP-OPEN-020` (vectors) kept; `HLP-OPEN-021` (link allocation with management traffic) added. |
| 0.3 (2026-12-17) | Project owner decisions: layouts of sections 4 and 7 confirmed (established) with every payload field described; the 0.3 ms link allocation holds in the normal gameplay profile and is relaxed to 0.6 ms while a management transfer runs (`HLP-OPEN-021` closed, `SAD-077`). Completed while detailing the fields: `address` added to SET_ROUTES; `hub_state` replaces a reserved byte in READ_NETWORK_STATE and NOTIFY; NC HEARTBEAT carries the generation and the NC's per-player bindings so a lost DEVICE is repaired; result code CONFLICT added; IN_PROGRESS repeated every 25 ms; per-command allowed states and completion bounds. Message vectors added (appendix A, `HLP-OPEN-020` closed). |
| 0.3 (2026-12-18) | REVIEW-002 correction cycle (owner dispositions of 2026-12-18): NC_RESET only on a confirmed UI request, never automatic (RR-002-02, `SAD-075`); per-player source freshness and fail-neutral binding mismatch (HLP-STS-004, RR-002-01, `SAD-078`); NC HEARTBEAT at least every 10 ms; AP loss during an ownership transition and its outcome in READ_NETWORK_STATE (RR-002-03, `SAD-079`); HELLO session epochs, bootstrap transfer size and full reconciliation after either restart (HELLO payload 28 bytes, RR-002-06); command cache, BUSY, MISMATCH, indeterminate outcomes, ID exhaustion and abandon time (RR-002-07); NC maintenance, activation record and READ_NC_UPDATE_STATE (RR-002-08); management-operation lifecycle (RR-002-09, `SAD-080`); long reads only in the management profile, overhead budget and per-entry sample age (RR-002-05); feedback output fence and event age (RR-002-22); frame classification order, resend rules, new counters 11 to 13 and real-time loss acceptance (RR-002-23). Vectors V2 and V3 regenerated; link version stays 1.0. |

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
request and response bodies, status and fault values), this document refers to the PS
definition and never redefines it.

Normative language and the F/D classification follow
[RPN-SRS section 1](SRS.md#1-purpose-and-interpretation). Identifiers `HLP-*` are never
reused. Every rule and layout in this document is an owner decision unless a row is
marked P (proposed, to be confirmed by the link prototype `SAD-PROTO-004`).

Terms: **AP** is the application processor and **NC** the network controller, both as
defined in the SRS glossary. "Discarded" always means: no effect at all, and the
counter named in section 9 incremented.

## 2. HLP-PROFILE: scope and conventions

| Item | Statement |
|---|---|
| Participants | Exactly two endpoints, the AP and the NC, point to point on the hub board (`ICD-LINK-001`) |
| Transfer initiator | The AP, as SPI master, starts every transfer; the NC requests one with DATA_READY (`SAD-075`) |
| Authority for peripherals and intent | AP: devices, controller state, player assignment, route intent, approvals, user data (`SAD-068`) |
| Authority for live network state | NC: owner, armed state, generation, installed routes, roster, automatic selection, lease (`SAD-068`) |
| Safety | The NC enforces every ownership and safety rule of `SAD-OWN-001` whatever the AP sends; no link message can bypass them |
| Version | Major and minor, one u8 each; this document is version **1.0**. Both endpoints require the same major and use the highest minor both support; a new minor only adds optional, negotiated content and never reinterprets a field |
| Encoding | As `PS-PROFILE`: little-endian, fixed-width integers (`u8/u16/u32`, `i16`), byte strings without terminator, reserved fields and bits sent zero and rejected if nonzero, booleans u8 0 or 1, no implicit padding, trailing bytes are errors. Text is UTF-8 without terminator |
| Payload maximum | 256 bytes per message |
| Outstanding commands | One at a time (section 5) |
| Player, port, address | Player 0..3 and port 0..3 as `PS-PROFILE`; adapter address 1..31 as on the bus |

## 3. HLP-PHY: use of the physical layer

The electrical boundary is `ICD-LINK-001`.

| Signal | Protocol use |
|---|---|
| SCK, MOSI, MISO, CS | AP master, NC slave on its hardware PL022 SPI controller in SPI mode 3 (CPOL 1, CPHA 1), 8-bit words, most significant bit first, 8 MHz, receive and transmit by DMA. Chip select stays asserted for a whole transfer: one transfer is one chip-select assertion |
| DATA_READY (NC to AP) | Level signal, active high: asserted while the NC holds a message not yet delivered to the AP; released when the transfer that delivers its last pending message ends. The AP starts a transfer whenever it sees DATA_READY asserted |
| NC_RESET (AP to NC) | Asserted by the AP only on an explicit user request from the UI, and only while the link is UP and a READ_NETWORK_STATE reply received in the current link session after that request reports hub state NO_OWNER; the AP asserts within 100 ms of that reply, and not at all if a later NOTIFY or HEARTBEAT reports another hub state; held for at least 10 ms. A UI-held or cached state is never authority to reset. The AP never asserts NC_RESET automatically: an NC that fails recovers through its own watchdog and BOOT_GUARD, and while the NC stays lost the UI shows the fault and asks the user to power-cycle the hub (`SAD-075`). There is no soft-reset command on the link |
| UART (NC TX to AP RX; AP TX reserved) | The NC's debug log stream, recorded in the AP's logs; not part of this protocol and never required for operation |

| ID | Class | Requirement | Status |
|---|---|---|---|
| HLP-PHY-001 | D | The AP shall leave at least 20 us between the end of one transfer (CS deasserted) and the start of the next, so the NC can rearm its DMA. | P (value) |
| HLP-PHY-002 | D | The NC shall prepare its transmit DMA before the next transfer can start, so the first byte it clocks out is the sync byte of a message (an IDLE if it has nothing else). | E |
| HLP-PHY-003 | D | The NC shall detect the end of a transfer from the CS rising edge and determine how many bytes it received and sent. | E; method P (GPIO interrupt on the CS pin) |

## 4. HLP-FRAME: transfer and message structure

A **transfer** is one chip-select assertion. In each transfer the AP sends at most one
message on MOSI and the NC sends at most one message on MISO, at the same time (full
duplex). A direction with nothing to send carries an IDLE message. Bytes after the end
of a message, up to the end of the transfer, are padding: sent as 0x00 and ignored. A
message is **received** when the transfer that carries it ends.

**Message format:**

| Offset | Type | Field | Description |
|---|---|---|---|
| 0 | u8 | sync | Always 0x5A. A direction whose first byte in a transfer is not 0x5A carries no message in that transfer (for example an NC whose DMA is not ready) and nothing is counted (HLP-FRM-001 step 1) |
| 1 | u8 | type | Message type (section 7); a type not defined for the sender's direction, or reserved, discards the message |
| 2 | u16 | seq | Sequence number of this message in the sender's direction (see below) |
| 4 | u16 | length | Payload length n in bytes, 0..256; it shall equal the fixed length of the type or lie within its bounds (section 7), otherwise the message is discarded |
| 6 | u16 | next_length | Payload length of the message the sender will send next, 0 if it has none pending. The AP uses the NC's value to size transfers (HLP-FRM-004); the NC ignores the AP's value |
| 8 | bytes[n] | payload | Type-specific content (section 7) |
| 8+n | u32 | crc | CRC-32C as `PS-FRAME` (reflected polynomial 0x82F63B78, initial value 0xFFFFFFFF, final XOR 0xFFFFFFFF) over bytes 0..7+n, little-endian |

The header and check take 12 bytes, so a message takes 12 + n bytes: at most 268 bytes,
0.268 ms at 8 MHz.

| ID | Class | Requirement |
|---|---|---|
| HLP-FRM-001 | D | A received message shall be classified in this order, and the first check that fails decides its fate and the single counter incremented (section 9): (1) first byte not 0x5A: no message, not counted; (2) `length` above 256: discarded (counter 12), since the CRC cannot be located; (3) the transfer ended before byte `12 + length`: truncated, discarded (counter 11); (4) `type` reserved or not defined for the sender's direction, or `length` not equal to the type's fixed length or outside its bounds: discarded (counter 1); (5) CRC failure: discarded (counter 0); (6) sequence number duplicate or old: discarded (counter 3); (7) invalid payload content: discarded (counter 1). Only a message that passes every check takes effect, and a discarded message never has a partial effect (`SRS-LINK-004`). |
| HLP-FRM-002 | D | IDLE is type 0x00 with length 0; every other type has a non-empty payload. |
| HLP-FRM-003 | D | All link buffers shall be statically bounded on the NC (`AFS-004`); the NC shall never wait on the link in its bus-timing paths (`SRS-LINK-007`). |
| HLP-FRM-004 | F | **Transfer sizing.** The AP shall size every transfer to at least 12 bytes plus the larger of its own message's payload and the NC's last announced `next_length`. The NC shall send in a transfer only a message whose length it announced in an earlier header (or an IDLE carrying the announcement). A message cut short by a too-short transfer is not delivered (counter 6 at the sender). A cut-short STATE or HEARTBEAT is not resent as it was: the sender replaces it in a later transfer by a message of the same type with its then-current content and the same sequence number. Every other cut-short message is sent again unchanged, with the same sequence number. |
| HLP-FRM-005 | D | Until the link is UP, the AP shall size every transfer to 40 bytes, the length of a HELLO with its header, so that either endpoint's HELLO is delivered without a prior announcement. When UP, after DATA_READY rises with no announcement yet received, the AP starts a short transfer (12 bytes plus its own message, if any) to read the announcement, then a transfer sized for the NC's message. |

**Sequence numbers.** Each direction keeps a 16-bit counter. The sender starts at 0 with
its HELLO after it starts and increments it by one, modulo 65536, for every message
except IDLE; an IDLE carries the last value used and is exempt from the checks below.
The receiver takes the sequence number of a valid HELLO as its reference and then
accepts a message only if `(seq - last_accepted) mod 65536` is 1 to 32767; any other
value is a duplicate or old message, discarded (counter 3). A difference above 1 is a
gap (counter 2): the messages in between were lost. Controller states older than the
newest received are therefore never applied.

## 5. HLP-TRANSACTION: transfer model

| ID | Class | Requirement |
|---|---|---|
| HLP-TRN-001 | F | The AP shall start a transfer promptly when a new complete controller state is ready, when a bound player's state refresh is due (HLP-STS-004), when it has a command or heartbeat to send, and when DATA_READY is asserted; it shall not poll periodically without cause (`SRS-LINK-002`, `SAD-LINK-013`). |
| HLP-TRN-002 | F | A pending STATE message shall go in the AP's next transfer, ahead of every other pending AP message. |
| HLP-TRN-003 | F | STATE, DEVICE, NOTIFY, HEARTBEAT, FEEDBACK and FEEDBACK_STOP are never acknowledged or retried; each is repaired by later messages as stated in section 7 (`SAD-LINK-012`). |
| HLP-TRN-004 | D | **Commands.** Each COMMAND carries a 16-bit command ID chosen by the AP, new for every new command; the REPLY echoes it. At most one command is outstanding. If no REPLY arrives within 50 ms the AP sends the identical command again (the same bytes, with the same command ID and a new sequence number), at most 3 times. A command that runs longer than 50 ms is answered IN_PROGRESS, repeated by the NC every 25 ms until the final REPLY; each IN_PROGRESS restarts the AP's 50 ms timer without counting as a retry. A BUSY reply means the command was not admitted and had no effect: the NC does not cache it, and the AP sends the identical command again after its 50 ms timer without counting a retry. The NC shall complete a command within its completion bound (section 7.4), counted from the first reception of its command ID. The AP abandons a command when 3 retries go unanswered, or at its completion bound plus 150 ms (the retransmission budget) after its first transmission, whichever comes first. |
| HLP-TRN-005 | D | **Flow control.** Management data moves stop-and-wait: one chunk per command, each chunk acknowledged by its REPLY before the next is sent; the NC answers BUSY when it cannot accept a chunk (HLP-TRN-004). |
| HLP-TRN-006 | D | **Command identity and outcome.** The command ID space and the NC's cached reply belong to one link session, identified by the pair of endpoint epochs (section 7.1): when a new session starts, the NC clears its cache and the AP restarts its command IDs at 1. The NC binds the command ID it is executing or holds a final REPLY for to the exact argument bytes of that command: the same ID with the same bytes is a retry, answered from the execution in progress (IN_PROGRESS) or from the cached final REPLY without executing again; the same ID with different bytes is answered MISMATCH without any effect. Within a session the AP never wraps the command ID: after using 65535 it sends no further command until it starts a new session (HELLO with a new epoch, HLP-STA-001), which it does when no owner is armed, or earlier only when a command is needed. For the AP a command is EXECUTING while IN_PROGRESS replies arrive, FINAL when its final REPLY has arrived, and INDETERMINATE when it was abandoned or the session changed before a final REPLY. The AP never re-sends an INDETERMINATE command blindly and never assumes it failed: it reconciles the outcome from durable or live state (READ_NETWORK_STATE for ownership, routes and roster; READ_NC_UPDATE_STATE for NC_UPDATE; the PS QUERY of the token, or the node's STATUS, for NODE_SERVICE). A command is therefore executed exactly once within one link session when its final REPLY is cached, and at most once, followed by reconciliation, across sessions. |

## 6. HLP-STATE: link states, start-up and loss

```text
              power-on / reset of this endpoint
                          |
                          v
     +----------->  LINK_DOWN  -- HELLO received ----------> NEGOTIATING
     |                                                           |
     |              HELLO echoing this endpoint's epoch,         |
     |              common major version                         |
     |                 UP  <-------------------------------------+
     |                 |          no common major version
     |                 |          -> INCOMPATIBLE (report, accept nothing else)
     |                 |
     |                 +-- HELLO with a new peer epoch --> NEGOTIATING (new session)
     |                 |
     |   no valid message from the peer for 50 ms
     +---  LOST  <-----+
```

| ID | Class | Requirement |
|---|---|---|
| HLP-STA-001 | F | **Session establishment.** After either endpoint starts, it chooses a new epoch (section 7.1) and sends HELLO before any other message, repeating it every 100 ms until it is UP; without a common major version neither endpoint accepts controller state or commands, and each reports the mismatch (`SRS-LINK-001`, `SAD-LINK-011`). On receiving a valid HELLO an endpoint records the sender's epoch and answers with its own HELLO echoing it, unless the received HELLO has its `up` flag set and already echoes the receiver's epoch. An endpoint enters UP when it receives a HELLO with a common version that echoes its own current epoch. While UP, a HELLO carrying the known peer epoch is a duplicate or a repeated answer and starts no new session; a HELLO carrying a different peer epoch means the peer restarted: the receiver ends the session (HLP-TRN-006), returns to NEGOTIATING and answers. A restart is therefore recognised at the peer's first HELLO, without waiting for LOST. |
| HLP-STA-002 | F | **Reconciliation.** Whenever a new session reaches UP, whichever endpoint restarted, the AP shall: stop every feedback effect it holds (`SAD-FB-001`); discard its bindings as known to the NC; read the NC's live network state (READ_NETWORK_STATE) and adopt it, changing it only by new requests (`SAD-068`); send DEVICE for each of the four players, with event 0 for a player with a device and event 1 for a player without one; then send STATE for every player. The NC keeps every player's record neutral in a new session until that player's DEVICE and a STATE with its binding have been received, and makes neutral any player whose binding is not announced in the new session. |
| HLP-STA-003 | F | **Heartbeat.** Every valid message counts as a heartbeat. An endpoint that has sent nothing for 10 ms sends HEARTBEAT; in addition the NC sends HEARTBEAT at least every 10 ms whatever its other traffic, so that its binding summary reaches the AP (section 7.6); the AP starts a transfer at least every 10 ms so the NC can send. An endpoint that receives no valid message from its peer for 50 ms declares the peer LOST and reports it (`SRS-LINK-005`, `SAD-074`). In real time, measured from the end of the last valid message (CS deasserted), loss is declared no earlier than 50 ms and no later than 51.5 ms: 50 ms plus the error of a monotonic clock within +/-1 % plus a timer-check granularity of at most 1 ms. |
| HLP-STA-004 | F | On loss of the AP, the NC applies `SAD-057`: it keeps the current owner armed, sends neutral records for every route, selects or arms no new owner, accepts no configuration change, and discards feedback events with a diagnostic. The neutral records reach the adapter within the 2 ms of `SRS-PERF-001` after loss is declared, so at most 53.5 ms after the last valid message; this bound is not the USB device-loss detection time of `SRS-IN-013` and is never used as one. A new AP epoch (HLP-STA-001) is handled as a loss of the AP followed by its return. An ownership transition in progress at the loss is resolved by `SAD-079`, and its outcome is reported in READ_NETWORK_STATE. When the link returns to UP and fresh complete states arrive (HLP-STA-002), routes resume in place without re-arming (`SRS-REL-003`). |
| HLP-STA-005 | F | On loss of the NC, and on a new NC epoch, the AP stops every feedback effect on physical devices and restores persistent outputs to their defaults (section 7.7); on loss it shows the fault (`SRS-LINK-005`, `SAD-FB-001`) and keeps sending HELLO. It never asserts NC_RESET automatically (section 3). |
| HLP-STA-006 | D | The NC shall keep its link pins as inputs until its link endpoint is initialised, so a booting NC never starts or corrupts a transfer (`ICD-LINK-001`). |
| HLP-STA-007 | D | An NC reset (by NC_RESET, watchdog, software or power) is seen by the AP as a HELLO with a new NC epoch, or as loss followed by such a HELLO; the NC passes through BOOT_GUARD on the bus (`SAD-OWN-001`) and reports its reset cause in HELLO. The reset cause is informative; it never shows that a given image started or was confirmed (READ_NC_UPDATE_STATE does). |

## 7. HLP-MSG: messages

Directions: AP to NC (A>N), NC to AP (N>A). A message of a type not defined for its
direction is discarded.

| Type | Name | Direction | Payload length | Section |
|---|---|---|---|---|
| 0x00 | IDLE | Both | 0 | 4 |
| 0x01 | HELLO | Both | 28 | 7.1 |
| 0x02 | HEARTBEAT | A>N: 4; N>A: 16 | as stated | 7.6 |
| 0x10 | STATE | A>N | 6 + entries, at most 186 | 7.2 |
| 0x11 | DEVICE | A>N | 21 to 53 | 7.3 |
| 0x20 | COMMAND | A>N | 4 + arguments, at most 256 | 7.4 |
| 0x21 | REPLY | N>A | 6 + result data, at most 256 | 7.4 |
| 0x30 | NOTIFY | N>A | 1 + event data | 7.5 |
| 0x40 | FEEDBACK | N>A | 17 | 7.7 |
| 0x41 | FEEDBACK_STOP | N>A | 2 | 7.7 |

Other type values are reserved for a later minor or major version.

### 7.1 HELLO

Sent by each endpoint when it starts, repeated until it is UP, and as the answer to a
received HELLO (HLP-STA-001). Payload, 28 bytes:

| Offset | Type | Field | Description |
|---|---|---|---|
| 0 | u8 | role | Sender's role: 0 AP, 1 NC. A HELLO whose role is not the peer's role is discarded |
| 1 | u8 | major | Link protocol major version the sender implements: 1 |
| 2 | u8 | min_minor | Lowest link minor version the sender supports: 0 |
| 3 | u8 | max_minor | Highest link minor version the sender supports, at least `min_minor`: 0 for this document |
| 4 | u16 | sw_major | Sender's software version, major part. AP: version of its system image (`SAD-069`); NC: version of its firmware image, as in the image header of `SAD-PERSIST-001`. Shown on the UI System screen and in diagnostic snapshots; never used to decide compatibility |
| 6 | u16 | sw_minor | Software version, minor part, as `sw_major` |
| 8 | u16 | sw_patch | Software version, patch part, as `sw_major` |
| 10 | u16 | max_payload | Largest payload the sender accepts: 256. The receiver never sends a larger payload |
| 12 | u8 | ps_major | NC: the PS wire major version it implements as bus master (1). AP: 0 |
| 13 | u8 | ps_max_minor | NC: the highest PS wire minor it implements (1, which provides CAPS kind 6, `SAD-045`). AP: 0 |
| 14 | u32 | hardware_id | NC: its update hardware ID (board and processor role), in the form of the image header and PS CAPS kind 2, which the AP compares with an update file before NC_UPDATE (`SAD-070`). AP: 0 |
| 18 | u8 | reset_cause | NC: cause of its latest reset: 0 power-on, 1 watchdog, 2 NC_RESET (RUN pin), 3 software reset (for example after NC_UPDATE activation), 4 recovery input, 255 unknown. Informative only (HLP-STA-007). AP: 0 |
| 19 | u8 | flags | Bit 0 `up`: 1 when the sender is UP in the session identified by `epoch` and `peer_epoch`. Bits 1..7 reserved |
| 20 | u32 | epoch | The sender's session epoch: a nonzero random value chosen each time the endpoint starts (the NC from its TRNG, the AP from the kernel's random source), unchanged until it starts again; 0 is invalid |
| 24 | u32 | peer_epoch | The epoch of the last valid HELLO the sender received from its peer since it started, 0 if none |

Each endpoint selects the highest minor within both `min_minor..max_minor` ranges. If the
majors differ or the ranges do not overlap, the link is INCOMPATIBLE (counter 4). The
pair (AP epoch, NC epoch) identifies a link session (HLP-TRN-006).

### 7.2 HLP-DATA-STATE: STATE

Carries the complete current controller state of one or more players. Payload: a
6-byte header followed by `count` entries.

| Offset | Type | Field | Description |
|---|---|---|---|
| 0 | u8 | count | Number of entries, 1..4 |
| 1 | u8 | reserved | 0 |
| 2 | u32 | ap_time_us | The AP's monotonic clock, in microseconds and truncated to 32 bits (it wraps after about 71.6 minutes), at the instant the oldest entry of this message became complete, so the age of every entry is bounded by the latency measured from it. Used only to measure latency (`SRS-PERF-007`); the NC records it with its own reception time in its latency trace and never uses it for scheduling |
| 6 | entries | entries | `count` entries in ascending player order, no player twice |

Each entry:

| Offset in entry | Type | Field | Description |
|---|---|---|---|
| 0 | u8 | player | Player 0..3 |
| 1 | u8 | flags | Bit 0 device present: 1 the entry carries the state of the player's bound device; 0 the player has no device and the NC sends a neutral record (`SAD-010`). Bits 1..7 reserved |
| 2 | u16 | binding | The player's binding counter (section 7.3) to which this state belongs |
| 4 | u8 | record_kind | With a device: the `PS-DATA-INPUT` record kind of the body (0 pad, 1 pad with pressure, 2 pointer, 3 keyboard). Without a device: 0xFF |
| 5 | bytes | body | With a device: the bytes of the `PS-DATA-INPUT` record of that kind from its offset 6 onwards, in the same layout: 26 bytes for a pad, 40 for a pad with pressure, 8 for a pointer, 8 for a keyboard. Without a device: absent |

An entry is therefore 31, 45, 13 or 13 bytes with a device and 5 without; the largest
STATE (four pads with pressure) has a 186-byte payload. A malformed entry (player out of
range or repeated, reserved bit set, unknown kind, wrong body length) discards the
whole message.

The NC handles each entry as follows (`HLP-STS-003`): if the binding differs from the
binding the NC holds for the player, the player's record becomes neutral (counter 10) and
stays neutral until a DEVICE with that binding has been received and validated against
the player's route and a STATE with that binding follows, so a lost DEVICE fails neutral
and is repaired by DEVICE (section 7.3); if the device-present flag is 0, or the record
kind differs from the record kind of the route to which the player is assigned, the
player's record becomes neutral (record kind mismatch counted, counter 10); otherwise the
body becomes the player's newest state. A state for a player with no route is kept and
used once the player is routed. When it builds the bus INPUT, the NC fills in the
record's port, player and sample sequence (`PS-DATA-INPUT` offsets 0 to 5).

| ID | Class | Requirement |
|---|---|---|
| HLP-STS-001 | F | Every STATE entry carries the complete current state of its player, never individual control transitions (`SRS-LINK-002`). |
| HLP-STS-002 | F | The NC keeps the newest valid state per player and selects it at each 1 ms bus boundary; states arriving within one cycle are coalesced to the newest (`SAD-SCHED-001`). |
| HLP-STS-003 | F | Each player has a 16-bit binding counter, incremented by the AP, modulo 65536, at every bind, unbind or replacement of that player's device and announced in DEVICE; the NC applies a state only if its binding equals the binding of the player's last DEVICE message, and otherwise makes the player's record neutral. |
| HLP-STS-004 | F | **Per-player source freshness** (`SAD-078`). While a player has a bound device whose source is healthy, the AP shall send a STATE entry for that player at least every 10 ms, also when its controls are unchanged. The link service shall emit an entry for a player only when the input producer of that player's device has delivered a report, or a positive health confirmation, within the preceding 10 ms; it never repeats an earlier entry on its own. The NC shall make a player's record neutral, without affecting the other players or the link, when it has received no entry carrying that player's current binding for 50 ms (counter 13); the player resumes with the next valid entry. Loss of the link or a new AP epoch neutralises every player (HLP-STA-004); a stale source, a lost device or a binding mismatch neutralises only the player concerned. |

### 7.3 DEVICE

Announces a change of the physical device bound to a player, with the capabilities the
NC needs to validate routes. Payload, 21 bytes plus the serial:

| Offset | Type | Field | Description |
|---|---|---|---|
| 0 | u8 | player | Player 0..3 |
| 1 | u8 | event | 0 connected: a device is bound to a player that had none; 1 disconnected: the player's device is removed or lost, or unbound by the user, or (during reconciliation, HLP-STA-002) the player has no device; 2 replaced: a different device is bound to a player that had one. On every event the NC sends a neutral record for the player until a STATE with the new binding arrives (`SRS-IN-010`); on 2 it also re-checks the route's source masks against the new capabilities (`SAD-033`) |
| 2 | u16 | binding | The player's binding counter after this event (HLP-STS-003) |
| 4 | u8 | transport | 0 USB, 1 Bluetooth Classic, 2 Bluetooth LE; 0xFF on event 1 |
| 5 | u8 | record_kind | The `PS-DATA-INPUT` record kind in which the AP represents the device (0..3); 0xFF on event 1 |
| 6 | u16 | vid | USB vendor ID; for Bluetooth, the vendor ID of the Device ID profile (Classic) or PnP ID (BLE) when the device reports one, otherwise 0; 0 on event 1 |
| 8 | u16 | pid | Product ID, from the same source as `vid`; 0 on event 1 |
| 10 | u32 | supplied_buttons | The controls the device supplies after the user's remapping (`SAD-029`), with the button-mask assignments of PS CAPS kind 0 for `record_kind`; 0 on event 1 |
| 14 | u16 | supplied_axes | As `supplied_buttons`, axis-mask assignments |
| 16 | u16 | supplied_pressure | As `supplied_buttons`, pressure-mask assignments; 0 unless `record_kind` is 1 |
| 18 | u8 | feedback_bits | The feedback outputs the device supports, with the `feedback_bits` assignments of PS CAPS kind 0; 0 on event 1 |
| 19 | u8 | reserved | 0 |
| 20 | u8 | serial_length | Length of `serial`, 0..32 |
| 21 | bytes | serial | Device identification text, UTF-8: the USB serial-number string, or for Bluetooth the device address as 17 characters `XX:XX:XX:XX:XX:XX`; empty when the device has none or on event 1. With `vid` and `pid` it identifies the device for lossy-mapping approvals (`SRS-UI-005`) |

A lost DEVICE leaves the player neutral, since the AP's next STATE carries a binding the
NC does not hold (section 7.2). It is repaired by the NC's HEARTBEAT, sent at least every
10 ms with the binding the NC holds for every player (section 7.6): when it differs from
the AP's binding, the AP sends DEVICE again for that player.

### 7.4 COMMAND and REPLY

A COMMAND asks the NC to execute one operation; the REPLY reports its result
(HLP-TRN-004). The AP's command expresses intent; the NC validates and executes it under
`SAD-OWN-001` and `SAD-SCHED-001`, and executes bus operations as PS exchanges in the
cycle's management slot with every PS admission and state rule.

COMMAND payload:

| Offset | Type | Field | Description |
|---|---|---|---|
| 0 | u16 | command_id | 1..65535, new for every new command and repeated unchanged in a retry (HLP-TRN-004); 0 is invalid |
| 2 | u8 | command | Command code (table below) |
| 3 | u8 | reserved | 0 |
| 4 | bytes | arguments | Command-specific; their length is the payload length minus 4 and shall match the command's definition |

REPLY payload:

| Offset | Type | Field | Description |
|---|---|---|---|
| 0 | u16 | command_id | The command ID of the COMMAND answered |
| 2 | u8 | command | The command code of the COMMAND answered |
| 3 | u8 | result | Result code (table below) |
| 4 | u8 | detail | Result-specific detail: for VALIDATION the index of the first failing route entry, or 0xFF when the route set does not cover every emulated port; for NODE_STATUS the PS-STATUS value returned by the node; for STATE on a NODE_SERVICE of an interrupted management operation, its outcome (section 7.8); otherwise 0 |
| 5 | u8 | reserved | 0 |
| 6 | bytes | result_data | Present only with result OK, as defined for the command |

**Result codes:**

| Value | Name | Meaning |
|---|---|---|
| 0 | OK | Done; `result_data` as defined for the command |
| 1 | IN_PROGRESS | Accepted and running; the final REPLY follows (HLP-TRN-004) |
| 2 | BUSY | Not admitted, without side effect and not cached; send the identical command again (HLP-TRN-004) |
| 3 | INVALID | Arguments malformed, of the wrong length or out of range |
| 4 | UNSUPPORTED | Unknown command, or not supported by the negotiated version |
| 5 | STATE | Not allowed in the current network or link state (see "allowed" per command) |
| 6 | NOT_FOUND | No such node in the roster, or no such item |
| 7 | VALIDATION | Route intent rejected against the adapter's CAPS (`detail` as above) |
| 8 | NODE_STATUS | The node answered with a PS error; `detail` is its PS-STATUS value |
| 9 | NODE_TIMEOUT | The node did not answer within its PS retry rules |
| 10 | ENABLE_REQUIRED | A physical enable is missing (the recovery button for NC_UPDATE activation) |
| 11 | CONFLICT | Commissioning found more than one enabled node, or an address or UID conflict (`SRS-NET-012`) |
| 12 | MISMATCH | The command ID is the one being executed or cached in this session, but the argument bytes differ (HLP-TRN-006); nothing was executed |

**Commands:**

| Code | Command | Allowed | Completion bound |
|---|---|---|---|
| 0x01 | READ_NETWORK_STATE | Always | 50 ms |
| 0x02 | SELECT_OWNER | Hub state NO_OWNER or ACTIVE; not in NC maintenance | 1 s |
| 0x03 | RELEASE_OWNER | Always | 500 ms |
| 0x04 | SET_ROUTES | Always; see below for an armed owner | 500 ms |
| 0x05 | SET_AUTO_SELECT | Always | 50 ms |
| 0x06 | SET_OPTION | Always; the adapter's PS rules apply | 200 ms |
| 0x07 | ROSTER_ADD | No owner armed | 2 s |
| 0x08 | ROSTER_DISCOVER | No owner armed | 10 s |
| 0x09 | ROSTER_REMOVE | No owner armed; not the selected owner | 50 ms |
| 0x0A | READ_CAPS | Always | 200 ms |
| 0x0B | READ_STATUS | Always | 50 ms |
| 0x0C | READ_DIAGNOSTICS | Always | 200 ms |
| 0x10 | PROMPT | Always | 200 ms |
| 0x20 | NODE_SERVICE | By the admission of the management operation it belongs to (section 7.8): MAINTENANCE, CONFIG, UPDATE and STORAGE writes only with no owner armed; a live-export STORAGE operation (`SAD-036`) also while an owner is armed | 1 s |
| 0x30 | NC_UPDATE | In NC maintenance (0x34) | 5 s |
| 0x31 | READ_LINK_DIAGNOSTICS | Always | 50 ms |
| 0x32 | READ_NC_DIAGNOSTICS | Always | 50 ms |
| 0x33 | READ_NC_UPDATE_STATE | Always | 50 ms |
| 0x34 | NC_MAINTENANCE | Enter: no owner armed and hub state NO_OWNER; leave: always | 200 ms |

While the AP is lost every command is impossible; when the link returns, a command not
allowed in the current state is answered STATE. Every command answers INVALID for
malformed arguments, NOT_FOUND for an address not in the roster, NODE_TIMEOUT or
NODE_STATUS for a failed bus exchange, in addition to the results listed below.

**0x01 READ_NETWORK_STATE.** No arguments. Reads the NC's live network state; used after
a new session reaches UP (HLP-STA-002), after a sequence gap in the NC's direction, and on
ROSTER_CHANGED. Its reply can exceed the normal-gameplay message bound, so while it is
outstanding the link is in the management profile (section 8). Result data:

| Offset | Type | Field | Description |
|---|---|---|---|
| 0 | u8 | owner | Address of the current or prospective owner (hub states PREPARE, ARMING, ACTIVE, RELEASING), 0 otherwise |
| 1 | u8 | armed | 1 in hub state ACTIVE (live input and lease renewal), otherwise 0 |
| 2 | u8 | automatic | 1 automatic selection enabled (`SRS-OWN-007`), 0 manual |
| 3 | u8 | hub_state | The `SAD-OWN-001` hub state: 0 BOOT_GUARD, 1 NO_OWNER, 2 PREPARE, 3 ARMING, 4 ACTIVE, 5 RELEASING, 6 FAULT |
| 4 | u32 | generation | Current route generation of the owner (`PS-OWNERSHIP`), 0 when none |
| 8 | u8 | route_count | Number of installed routes, 0..4 |
| 9 | entries | routes | `route_count` entries of 6 bytes: `port:u8` (0..3), `player:u8` (0..3), `peripheral_id:u16` and `mapping_id:u16` (the adapter's CAPS kind 0 IDs) |
| 9+6r | u8 | node_count | Number of roster nodes, 0..31 |
| 10+6r | entries | nodes | `node_count` entries of 3 bytes: `address:u8` (1..31); `state:u8`, the node's latest PS STATUS state (0..5), or 254 offline (no answer to the status scan), 253 not yet scanned since BOOT_GUARD; `activity:u8`, PS STATUS activity (0 UNKNOWN, 1 INACTIVE, 2 ACTIVE) |
| 10+6r+3k | u8 | transition | Outcome of the last ownership transition interrupted by a loss of the AP (`SAD-079`), kept until this command next reads it: 0 none; 1 abandoned before any bus step, the previous owner (if any) kept; 2 completed as a release, no owner armed; 3 new owner confirmed armed and kept; 4 new owner not confirmed, its lease left to expire, no owner armed |

The largest result has 128 bytes (four routes, 31 nodes).

**0x02 SELECT_OWNER.** Arguments: `address:u8`, the roster node to select. The NC runs the
`SAD-OWN-001` transition engine: if another owner is armed it is released first; it then
configures the routes last set for this address by SET_ROUTES and arms. Answered
IN_PROGRESS, then OK once the hub state is ACTIVE with the new owner. VALIDATION when no
route set was given for the address or it is rejected; STATE in hub state FAULT or
BOOT_GUARD. No result data.

**0x03 RELEASE_OWNER.** No arguments. Releases the current owner (RELEASING, then
NO_OWNER) and disables nothing else. OK when the hub state is NO_OWNER, including when no
owner existed. No result data.

**0x04 SET_ROUTES.** Sets the route intent for one adapter. Arguments: `address:u8`,
`count:u8` (1..4), then `count` route entries of 15 bytes in ascending port order:

| Offset in entry | Type | Field | Description |
|---|---|---|---|
| 0 | u8 | port | Emulated port 0..3 of the adapter; every port the adapter advertises shall appear exactly once (`SRS-IN-019`) |
| 1 | u8 | player | Player 0..3 assigned to the port; no player twice |
| 2 | u16 | peripheral_id | Virtual peripheral selected for the port (CAPS kind 0) |
| 4 | u16 | mapping_id | Mapping selected for the port (CAPS kind 0) |
| 6 | u32 | source_buttons | Source mask sent in ROUTES: the controls of the bound device after remapping, or, without a device, the mapping's required controls (`SAD-033`); PS CAPS kind 0 assignments |
| 10 | u16 | source_axes | As `source_buttons`, for axes |
| 12 | u16 | source_pressure | As `source_buttons`, for pressure |
| 14 | u8 | approved | 1 the user has approved this lossy mapping for this device, route and mapping (`SRS-UI-005`); 0 otherwise. A mapping whose CAPS kind 0 flag bit 0 is set is rejected with VALIDATION unless `approved` is 1 |

The NC validates the set against the adapter's CAPS without side effects and stores it
for the address in RAM. If the address is not the armed owner, the set is used at the
next SELECT_OWNER. If it is the armed owner, each changed route is applied as one
ROUTES_AMEND (`SAD-OWN-001`); a change of `peripheral_id` on an armed owner is answered
STATE, since a peripheral change needs release, configure and arm. No result data.

**0x05 SET_AUTO_SELECT.** Arguments: `enabled:u8` (0 or 1). Stored in the NC's
configuration store (`SAD-068`); automatic selection follows `SAD-OWN-001`. No result
data.

**0x06 SET_OPTION.** Arguments: `address:u8`, `port:u8` (0..3, or 0xFF for a device-wide
option), `option:u16` (a CAPS kind 5 option ID), `value:u8` (0..value_count-1). The NC
sends the PS OPTION request; the adapter persists the value. No result data.

**0x07 ROSTER_ADD.** No arguments. Runs "add adapter" (`SRS-NET-012`): discovers the
single node whose commissioning enable is asserted and assigns it the lowest free address
1..31. NOT_FOUND when no node is enabled; CONFLICT when more than one answers. Result
data: `uid:bytes[16]` (the node's 128-bit UID), `address:u8` (the address assigned).

**0x08 ROSTER_DISCOVER.** No arguments. Runs the enumeration of unknown nodes
(`SRS-NET-011`, `PS-DISCOVERY`) and assigns addresses to every node found. Result data:
`found:u8`, the number of nodes added; the NC then sends NOTIFY ROSTER_CHANGED.

**0x09 ROSTER_REMOVE.** Arguments: `address:u8`. Removes the node from the roster in the
NC's configuration store; the node keeps its own address record until it is
re-commissioned. No result data.

**0x0A READ_CAPS.** Arguments: `address:u8`, `kind:u8`, `index:u16`, as the PS CAPS
request. Result data: the PS CAPS response body. CAPS lists are immutable for a boot ID,
so the NC may answer from a copy read since the node's last HELLO. A PS NOT_FOUND, which
ends a list, is answered NODE_STATUS with `detail` NOT_FOUND. Kind 6 is available only
for a node that negotiated PS minor 1.

**0x0B READ_STATUS.** Arguments: `address:u8`. Result data: the PS STATUS response body
from the NC's latest status scan of the node (at most 124 ms old, `SAD-SCHED-001`); no
extra bus exchange is made. NODE_TIMEOUT when the node did not answer its latest scan.

**0x0C READ_DIAGNOSTICS.** Arguments: `address:u8`, `counter:u16` (a PS DIAGNOSTICS
counter ID). Result data: the PS DIAGNOSTICS response body.

**0x10 PROMPT.** Arguments: `address:u8`, then the PS PROMPT request body. The adapter
display shows the item (`SRS-NET-015`). No result data.

**0x20 NODE_SERVICE.** Arguments: `address:u8`, `opcode:u8` (the PS opcode 0x30
MAINTENANCE, 0x31 STORAGE, 0x40 CONFIG or 0x60 UPDATE), then the PS request body of that
opcode, at most 192 bytes. The NC performs one PS exchange. Result data: the PS response
body. This is the carrier of every management transfer to an adapter (section 7.8).

**0x30 NC_UPDATE.** Arguments: the PS UPDATE request body (subcommand and its fields,
`PS-SVC-UPDATE`), applied to the NC's own image slots with the profile of `SAD-030`.
Result data: the PS UPDATE response body. Accepted only in NC maintenance (0x34). For
ACTIVATE the NC samples the hub's recovery button, its physical update enable, at that
instant and enforces it in its own firmware whatever the AP sends; without it the answer
is ENABLE_REQUIRED. An accepted ACTIVATE is ordered as follows: the NC first writes a
durable activation record (target slot, target version and SHA-256, state "trial
pending") to its configuration store; it then sends the OK REPLY; it resets after the
transfer that delivers that REPLY ends, or 100 ms after queuing it if no transfer
occurs. After the reset the AP sees a HELLO with a new NC epoch; it determines the result
only from READ_NC_UPDATE_STATE, never from `reset_cause`, and never sends ACTIVATE again
automatically.

**0x31 READ_LINK_DIAGNOSTICS.** No arguments. Result data: the fourteen counters of
section 9 held by the NC, `u32` each, in table order (56 bytes).

**0x32 READ_NC_DIAGNOSTICS.** Arguments: `counter:u16`, a counter ID in the PS
DIAGNOSTICS numbering, read from the NC's own counters. Result data: `counter:u16,
value:u32`.

**0x33 READ_NC_UPDATE_STATE.** No arguments. Reads the NC's durable image state, kept in
its configuration store across resets. Result data, 16 bytes: `running_slot:u8` (0 or 1);
`image_state:u8` (0 confirmed, 1 running on trial); `last_activation:u8` (0 none
recorded, 1 trial pending or running, 2 confirmed, 3 rolled back to the previous slot);
`reserved:u8`; the running image's version `major:u16, minor:u16, patch:u16`; the version
of the last activated image, `major:u16, minor:u16, patch:u16` (zeros if none). An
activation succeeded only when `last_activation` is 2 and the running version equals the
activated version. The NC's trial image confirms itself when its link reaches UP and its
self-test passes within 60 s of starting, otherwise its boot stage returns to the
previous slot (`SAD-030`).

**0x34 NC_MAINTENANCE.** Arguments: `enter:u8` (1 enter, 0 leave). Entering NC maintenance
requires no owner armed and hub state NO_OWNER. In NC maintenance the NC refuses
SELECT_OWNER (STATE) and every ARM, suspends automatic selection, and accepts NC_UPDATE.
Leaving discards a staged image that was not activated. NC maintenance also ends when an
OK ACTIVATE resets the NC, and when the AP is lost before ACTIVATE, in which case the NC
discards the staged image. No result data.

### 7.5 NOTIFY

Reports a change of network state. Payload: `event:u8`, then:

| Event | Data | Description |
|---|---|---|
| 0 NETWORK_CHANGED | `owner:u8, armed:u8, automatic:u8, hub_state:u8, generation:u32` | Fields as READ_NETWORK_STATE; sent on every change of any of them |
| 1 NODE_CHANGED | `address:u8, state:u8, activity:u8, reserved:u8, fault:u16` | A roster node's state or activity (as READ_NETWORK_STATE) or its PS STATUS fault value changed |
| 2 ROSTER_CHANGED | none | Nodes were added or removed; the AP reads READ_NETWORK_STATE |
| 3 NC_FAULT | `fault:u16` | The NC raised a fault, in PS STATUS fault values; 0 when it clears |

NOTIFY is not acknowledged. A lost NETWORK_CHANGED is corrected by the next NC
HEARTBEAT (section 7.6); after any sequence gap in the NC's direction the AP reads
READ_NETWORK_STATE.

### 7.6 HEARTBEAT

Sent after 10 ms without another message; the NC also sends it at least every 10 ms
whatever its other traffic (HLP-STA-003).

From the AP, 4 bytes:

| Offset | Type | Field | Description |
|---|---|---|---|
| 0 | u8 | health | Bit 0 every input service running; bit 1 the UI running; other bits reserved. Recorded by the NC in its diagnostics; it never changes NC behaviour. A failed input producer is detected per player by HLP-STS-004, not by these bits |
| 1 | bytes[3] | reserved | 0 |

From the NC, 16 bytes:

| Offset | Type | Field | Description |
|---|---|---|---|
| 0 | u8 | owner | As READ_NETWORK_STATE |
| 1 | u8 | armed | As READ_NETWORK_STATE |
| 2 | u8 | automatic | As READ_NETWORK_STATE |
| 3 | u8 | hub_state | As READ_NETWORK_STATE |
| 4 | u32 | generation | As READ_NETWORK_STATE |
| 8 | u16[4] | bindings | The binding the NC holds for players 0 to 3 (HLP-STS-003); a difference from the AP's binding makes the AP send DEVICE again |

### 7.7 FEEDBACK and FEEDBACK_STOP

FEEDBACK carries one feedback event that the NC has fetched with FEEDBACK_POLL and
validated (session, generation, port, player). The NC acknowledges the event on the bus
itself. Payload, 17 bytes:

| Offset | Type | Field | Description |
|---|---|---|---|
| 0 | u32 | generation | Route generation of the event |
| 4 | u8 | port | Port 0..3 of the event |
| 5 | u8 | player | Player 0..3 routed to that port; the AP drives that player's currently bound device only if its binding has not changed since the generation began (`SRS-OWN-011`) |
| 6 | u8 | kind | `PS-SVC-FEEDBACK` kind: 0 rumble, 2 constant force, 3 spring, 4 damper, 5 keyboard LEDs |
| 7 | u16 | duration_ms | Effect duration, as `PS-SVC-FEEDBACK` |
| 9 | u16 | value0 | First value of the kind, as `PS-SVC-FEEDBACK` |
| 11 | u16 | value1 | Second value, as `PS-SVC-FEEDBACK` |
| 13 | u16 | value2 | Third value, as `PS-SVC-FEEDBACK` |
| 15 | bytes[2] | reserved | 0 |

Events wait in a bounded NC queue that keeps only the newest event per player and kind;
replaced events are counted (counter 9). FEEDBACK is not acknowledged: adapters refresh
held effects every 50 ms (`AFS-033`) and every effect has a bounded duration, so a lost
event is repaired by the next refresh. An event older than its `duration_ms`, counted
from the instant the NC fetched it from the adapter, is discarded wherever it waits: in
the NC's queue (counter 9) or at the AP before it is applied.

FEEDBACK_STOP, 2 bytes: `reason:u8` (0 revoke, 1 lease expiry, 2 owner change) and
`players:u8` (bit n set for player n). The AP stops every effect of those players at once
(`SAD-FB-001`). FEEDBACK_STOP is not retried; a lost one is covered by the output fence
below and by the effects' bounded duration.

**Output fence** (`SAD-FB-001`). The AP tags every effect it drives, and every persistent
output it sets (keyboard lock LEDs), with the player's binding, the NC epoch (section 7.1)
and the event's generation. When any of the three changes for a device (a new binding, a
new NC epoch, or a generation or owner change reported by NOTIFY or the NC HEARTBEAT),
the AP stops that device's effects and restores its persistent outputs to their default
(lock LEDs off). The AP checks the fence against every NC HEARTBEAT, so a lost
FEEDBACK_STOP or NOTIFY is corrected within one heartbeat interval.

### 7.8 Management transfers

A **management transfer** is a sequence of NODE_SERVICE or NC_UPDATE commands that moves
data between the USB drive and a node. It is active from its first command until the
REPLY to its last command, or until the AP abandons it.

| Operation | Carried by |
|---|---|
| Adapter maintenance admission and release | NODE_SERVICE with MAINTENANCE |
| Accessory image import and export, live export (`SAD-036`) | NODE_SERVICE with STORAGE |
| Adapter configuration import and export | NODE_SERVICE with CONFIG |
| Adapter firmware update | NODE_SERVICE with UPDATE |
| NC firmware update (`SAD-070`); activation needs the recovery button | NC_MAINTENANCE, then NC_UPDATE |

Each command moves at most one PS chunk (183 bytes), within the 256-byte payload
(HLP-TRN-005). The other management functions (PROMPT, the READ commands for diagnostic
snapshots and console names) are single short commands, not management transfers.

**Management-operation lifecycle** (`SAD-080`). The NC keeps one record per admitted
management operation on an adapter, with its target address and PS token. Its phases are:

| Phase | Entered by | Survives an owner change involving the target adapter, or AP loss? |
|---|---|---|
| OPEN | MAINTENANCE enter (maintenance operations), or STORAGE OPEN_READ mode 1 (live export); admission is checked here, once | No: aborted |
| STAGING | OPEN_WRITE, BEGIN and the WRITE chunks | No: aborted |
| Live READ | READ chunks of a live-export token | No: aborted |
| WORKING | COMMIT, VERIFY or ACTIVATE accepted | Yes: it cannot be interrupted safely; the NC polls the token with QUERY to its final state |
| CLOSE | CLOSE, then MAINTENANCE leave | Performed by the NC itself if the AP is absent |

Admission at OPEN replaces a per-command state check: the later NODE_SERVICE commands of
an admitted operation, including the QUERY and CLOSE of a live export, are accepted for
the life of the operation unless it is aborted. An operation is aborted when the target
adapter is revoked or armed (an owner change involving it, manual or automatic) or when
the AP is lost; operations on other adapters continue. On abort the NC closes the token
and, for a maintenance operation, leaves maintenance on the adapter by itself, without AP
intent; a WORKING operation is first polled to DONE or FAILED. The NC keeps the final
result of each operation (completed, failed with its PS-STATUS, or aborted with its
reason) until the AP reads it: the next NODE_SERVICE for that operation is answered STATE
with `detail` 1 aborted by an owner change, 2 aborted by AP loss, 3 interrupted while
WORKING and completed (DONE), or 4 interrupted while WORKING and FAILED; the AP shows the
result in the UI and the user may retry.
Automatic selection takes precedence over management operations that are not WORKING and
is never delayed by an export; it does not arm an adapter with a WORKING persistent
operation until that operation completes (the PS ARM precondition). The NC's own update
follows NC maintenance (0x34).

## 8. HLP-TIMING

| Quantity | Value |
|---|---|
| SPI clock | 8 MHz, 1 us per byte |
| Largest message | 268 bytes, 0.268 ms (256-byte payload) |
| Largest STATE (four pads with pressure) | 198 bytes, 0.198 ms |
| Gap between transfers | At least 20 us (HLP-PHY-001, value P) |
| HELLO repetition until UP | 100 ms |
| Heartbeat | Sent after 10 ms without another message; from the NC at least every 10 ms |
| Loss detection | No valid message from the peer for 50 ms (`SAD-074`); in real time 50 to 51.5 ms after the end of the last valid message (HLP-STA-003) |
| Per-player source freshness | Entry at least every 10 ms per bound player; neutral after 50 ms without one (HLP-STS-004) |
| Command retry | 50 ms, at most 3 repeats; BUSY resent without counting; IN_PROGRESS every 25 ms; abandoned at the completion bound of section 7.4 plus 150 ms (HLP-TRN-004) |
| NC_RESET | Only on a confirmed UI request (section 3), never automatic; held at least 10 ms |
| Effect on the bus | Link activity never delays a bus input slot or bus response deadline (`SRS-LINK-007`) |

**Link allocation** (`SAD-077`). The link time of a controller state is measured from the
instant the sample of each entry is complete at the AP to the end of the transfer that
carries it to the NC; every entry of a STATE is measured, not only the newest
(`ap_time_us`, section 7.2). Its allocation within the 1 ms hub-processing target of
`SRS-PERF-004` (USB devices) is:

| Profile | Allocation | Worst case by this layout |
|---|---|---|
| Normal gameplay: link UP, no link errors, no management transfer active (section 7.8), no READ_NETWORK_STATE outstanding and no NC_MAINTENANCE or NC_UPDATE in progress | 0.3 ms | 0.276 ms of transfers plus the gap and overheads |
| Management: a management transfer active (maintenance; including a live accessory export while an owner is armed, `SAD-036`), or a READ_NETWORK_STATE outstanding (including the automatic reads after a sequence gap or ROSTER_CHANGED, section 7.4) | 0.6 ms | 0.536 ms of transfers plus the gap and overheads |

**Admission of long messages.** In the normal profile no message longer than 78 bytes
other than STATE is sent in either direction: the AP's longest is SET_ROUTES (66-byte
payload, 78 bytes) and the NC's longest is the REPLY to READ_LINK_DIAGNOSTICS (74 bytes).
A command whose REPLY can be longer (READ_NETWORK_STATE, NODE_SERVICE, NC_UPDATE) puts the
link into the management profile from its first transmission until its final REPLY.
Long replies are therefore not split: the largest message fits the management profile.

**Overhead budget.** Worst case in normal gameplay: a state that becomes complete just
after a 78-byte transfer starts waits for that transfer, the gap between transfers and
its own 198-byte transfer: 276 us of transfer time. Worst case with a management
transfer: a 268-byte transfer, the gap, then a 268-byte transfer in which the STATE
travels alongside a 256-byte NC reply: 536 us of transfer time. The remaining time is the
budget for the gap (at least 20 us, HLP-PHY-001) plus the AP's wake-up, chip-select set-up
and controller overheads of both transfers: at most 24 us in the normal profile and 64 us
in the management profile. The maximum gap and overheads are measured by `SAD-PROTO-004`;
if they exceed the budget, the longest non-STATE message admitted in the normal profile is
reduced by the excess, so that the profile stays within 0.3 ms. The allocations are not
changed. A transient link error (CRC failure, sequence gap, truncation) is recovered by
the next complete STATE and is not part of either profile's worst case. Management
transfers are maintenance operations, not expected during play (project owner,
2026-12-16); the end-to-end bound of `SRS-PERF-004` is passed on its measured maximum in
both profiles (`SRS-V-007`, HLP-V-003).

## 9. HLP-DIAG: link diagnostics

Each endpoint keeps these saturating `u32` counters, in this order, readable with
READ_LINK_DIAGNOSTICS (the NC's) and shown on the UI Network screen with the AP's own
(`SAD-UI-001`):

| Index | Counter |
|---|---|
| 0 | Messages discarded for a CRC failure (HLP-FRM-001 step 5) |
| 1 | Messages discarded for an invalid type or length for the type (step 4) or invalid payload content (step 7) |
| 2 | Sequence gaps |
| 3 | Duplicate or old messages discarded (step 6) |
| 4 | Version-negotiation failures |
| 5 | Peer losses (LOST entered) |
| 6 | Messages cut short by a too-short transfer at the sender, then resent or replaced (HLP-FRM-004) |
| 7 | Command retries (AP) or repeated command IDs served from the execution in progress or the cache (NC) |
| 8 | BUSY replies |
| 9 | Coalesced, expired or dropped feedback events |
| 10 | STATE entries made neutral for a binding mismatch or a record-kind mismatch (NC; 0 on the AP) |
| 11 | Messages discarded as truncated by the end of the transfer (step 3) |
| 12 | Messages discarded for a length above 256 (step 2) |
| 13 | Players made neutral for a stale source (HLP-STS-004; NC; 0 on the AP) |

A transfer direction without the sync byte (step 1) carries no message and is not
counted.

## 10. Verification

| ID | Verifies | Method and acceptance evidence | SRS entry |
|---|---|---|---|
| HLP-V-001 | Sections 4, 5 and 7.7, `SRS-LINK-002..004` | T/F: injected loss, duplication, reordering, truncation and corruption of each message type, each detected and classified in the order of HLP-FRM-001 with its own counter and without partial effect; a cut-short STATE or HEARTBEAT replaced with current content and every other message resent unchanged; commands under lost replies, IN_PROGRESS, BUSY (never cached, resent without counting a retry), MISMATCH for a reused ID with different bytes, abandonment at the completion bound plus 150 ms, an INDETERMINATE command reconciled from state without blind replay, and ID exhaustion starting a new session; feedback: lost FEEDBACK_STOP, a swapped device, an NC restart and an AP service restart each stop effects and restore lock LEDs through the output fence; an expired event discarded | SRS-V-008, SRS-V-017 |
| HLP-V-002 | Section 6, sections 7.2 to 7.4, `SRS-LINK-001`, `SRS-LINK-005`, `SRS-REL-003` | T/F: negotiation with matching and mismatching versions and with disjoint minor ranges; a lost final HELLO, a duplicated and a reordered HELLO, and a quick NC reset whose HELLO arrives within 50 ms, each handled by the epoch rules without a false or missed restart; full reconciliation after either restart (DEVICE for all four players, absent players unbound); AP restart with an owner armed adopts the live state; loss of each endpoint declared between 50 and 51.5 ms after the end of the last valid message, with the timestamp origin recorded, and AP-loss neutral records at the adapter within 53.5 ms; AP loss injected at every step of SELECT_OWNER, RELEASE_OWNER, automatic selection and SET_ROUTES, including a lost ARM reply and a partly applied route set, resolved by `SAD-079` and reported in READ_NETWORK_STATE; with a held non-neutral input and unrelated traffic continuing: a stalled input producer, a dropped DEVICE unbind, dropped STATE messages and a swapped device each make only that player neutral within 50 ms plus the 2 ms path to the adapter; NC_RESET never asserted automatically, only on a UI request confirmed by a fresh READ_NETWORK_STATE; reset cause reported; a lost DEVICE repaired through the NC HEARTBEAT bindings; NC update: activation without the recovery button refused, each lost reply, power cut at each step, trial rollback and confirmation, with the outcome read from READ_NC_UPDATE_STATE | SRS-V-012, SRS-V-016, SRS-V-017 |
| HLP-V-003 | Section 8, `SRS-LINK-007` | H: STATE link time measured for every entry from its completed sample with correlated clocks, in both profiles of section 8: maximum within 0.3 ms and 0.6 ms; maximum gap and set-up overheads within the overhead budget; bus slots and response deadlines unaffected at maximum link traffic (`ICD-VER-032`, `ICD-VER-033`) | SRS-V-007, SRS-V-017 |
| HLP-V-004 | Section 7, appendix A | T: every message type and command exercised against a host simulation of the NC (`AFS-051`); both endpoints' codecs reproduce every vector of appendix A byte for byte | SRS-V-017 |
| HLP-V-005 | Section 7.8, `SAD-080` | T/F: a management operation interrupted in STAGING, WORKING, live READ and CLOSE by a manual owner change, by automatic selection and by AP loss: STAGING and live READ aborted, WORKING completed and polled, the token closed and maintenance left by the NC, the outcome returned in `detail`; operations on other adapters unaffected | SRS-V-015, SRS-V-017 |

## 11. Open items

All items `HLP-OPEN-001` to `HLP-OPEN-021` are closed: 001 to 019 on 2026-12-16, 020
(vectors, appendix A) and 021 (link allocation with management traffic, section 8) on
2026-12-17. Values marked P are confirmed by the link prototype `SAD-PROTO-004`.

## Appendix A - HLP-VECTORS: message vectors

Each vector gives one complete message as sent on MOSI (A>N) or MISO (N>A), without
padding, as hexadecimal bytes in transmission order. The CRC check value of `PS-FRAME`
applies: ASCII `123456789` gives `0xE3069283`. Codecs of both endpoints shall encode
the stated fields to exactly these bytes and decode these bytes to exactly these fields
(HLP-V-004). Field values are examples, not defaults.

**V1** (N>A, 12 bytes, CRC `0xC21D8E98`). IDLE from the NC before any message, no message pending.

```text
5A 00 00 00 00 00 00 00 98 8E 1D C2
```

**V2** (A>N, 40 bytes, CRC `0xDCAFF308`). HELLO from the AP: role 0, link 1.0..1.0, software 1.0.0, max_payload 256, flags 0, epoch 0xA1B2C3D4, peer_epoch 0 (no HELLO received yet).

```text
5A 01 00 00 1C 00 00 00 00 01 00 00 01 00 00 00 00 00 00 01 00 00 00 00
00 00 00 00 D4 C3 B2 A1 00 00 00 00 08 F3 AF DC
```

**V3** (N>A, 40 bytes, CRC `0x3638D04F`). HELLO from the NC answering V2: role 1, link 1.0, software 1.2.3, PS 1.1, hardware_id 0x00020001, reset_cause 0 power-on, flags 0, epoch 0x5E6F7081, peer_epoch 0xA1B2C3D4; next_length 16 announces a HEARTBEAT.

```text
5A 01 00 00 1C 00 10 00 01 01 00 00 01 00 02 00 03 00 00 01 01 01 01 00
02 00 00 00 81 70 6F 5E D4 C3 B2 A1 4F D0 38 36
```

**V4** (A>N, 49 bytes, CRC `0xB9A0E4CF`). STATE seq 5: one entry, player 0, device present, binding 3, pad record (valid_buttons 0x0000FFFF, buttons 0x00000005, valid_axes 0x000F, axes 1000, -1000, then 0), ap_time_us 1000000.

```text
5A 10 05 00 25 00 00 00 01 00 40 42 0F 00 00 01 03 00 00 FF FF 00 00 05
00 00 00 0F 00 E8 03 18 FC 00 00 00 00 00 00 00 00 00 00 00 00 CF E4 A0
B9
```

**V5** (A>N, 23 bytes, CRC `0xE8F6B2A6`). STATE seq 6: player 2 without a device, binding 7, ap_time_us 2000000.

```text
5A 10 06 00 0B 00 00 00 01 00 80 84 1E 00 02 00 07 00 FF A6 B2 F6 E8
```

**V6** (A>N, 37 bytes, CRC `0xC00AEC1E`). DEVICE seq 4: player 0 connected, binding 3, USB, record kind 0, VID 0x045E, PID 0x028E, buttons 0x0000FFFF, axes 0x003F, rumble, serial "AB12".

```text
5A 11 04 00 19 00 00 00 00 00 03 00 00 00 5E 04 8E 02 FF FF 00 00 3F 00
00 00 01 00 04 41 42 31 32 1E EC 0A C0
```

**V7** (A>N, 17 bytes, CRC `0x354FBDE7`). COMMAND seq 7: command_id 1, SELECT_OWNER address 2.

```text
5A 20 07 00 05 00 00 00 01 00 02 00 02 E7 BD 4F 35
```

**V8** (N>A, 18 bytes, CRC `0xA6349F27`). REPLY seq 9: command_id 1, SELECT_OWNER, IN_PROGRESS.

```text
5A 21 09 00 06 00 00 00 01 00 02 01 00 00 27 9F 34 A6
```

**V9** (N>A, 18 bytes, CRC `0x50E77109`). REPLY seq 10: command_id 1, SELECT_OWNER, OK.

```text
5A 21 0A 00 06 00 00 00 01 00 02 00 00 00 09 71 E7 50
```

**V10** (A>N, 33 bytes, CRC `0x105FC969`). COMMAND seq 8: command_id 2, SET_ROUTES for address 2, one route: port 0, player 0, peripheral 1, mapping 1, source buttons 0x0000FFFF, axes 0x000F, pressure 0, approved 0.

```text
5A 20 08 00 15 00 00 00 02 00 04 00 02 01 00 00 01 00 01 00 FF FF 00 00
0F 00 00 00 00 69 C9 5F 10
```

**V11** (N>A, 28 bytes, CRC `0x9CBFB706`). HEARTBEAT seq 11 from the NC: owner 2, armed, manual, hub state ACTIVE, generation 0x11, bindings 3, 0, 7, 0.

```text
5A 02 0B 00 10 00 00 00 02 01 00 04 11 00 00 00 03 00 00 00 07 00 00 00
06 B7 BF 9C
```

**V12** (A>N, 16 bytes, CRC `0x5FD3709F`). HEARTBEAT seq 9 from the AP: input services and UI running.

```text
5A 02 09 00 04 00 00 00 03 00 00 00 9F 70 D3 5F
```

**V13** (N>A, 21 bytes, CRC `0xCDF132AF`). NOTIFY seq 12: NETWORK_CHANGED, owner 2, armed, manual, ACTIVE, generation 0x11.

```text
5A 30 0C 00 09 00 00 00 00 02 01 00 04 11 00 00 00 AF 32 F1 CD
```

**V14** (N>A, 29 bytes, CRC `0xC74F549F`). FEEDBACK seq 13: generation 0x11, port 0, player 0, rumble, 100 ms, low 0x8000, high 0x4000.

```text
5A 40 0D 00 11 00 00 00 11 00 00 00 00 00 00 64 00 00 80 00 40 00 00 00
00 9F 54 4F C7
```

**V15** (N>A, 14 bytes, CRC `0xBC22DEB3`). FEEDBACK_STOP seq 14: revoke, players 0 and 2.

```text
5A 41 0E 00 02 00 00 00 00 05 B3 DE 22 BC
```

# Hub Link Protocol Specification

| Control field | Value |
|---|---|
| Document ID | RPN-HLP |
| Revision | 0.3 |
| Status | Skeleton - draft for review; structure and established rules only |
| Date | 2026-12-12 |
| Link protocol version | Not yet assigned (`HLP-OPEN-001`) |
| Companion documents | [RPN-SRS](SRS.md), [RPN-ICD](ICD.md), [RPN-SAD](SAD.md), [RPN-PS](PS.md), [RPN-AFS](AFS.md) |

| Revision | Change history |
|---|---|
| 0.3 (2026-12-12) | First issue as a skeleton (`SAD-LINK-010`): scope, roles, physical-layer mapping, frame and transaction requirements, link states, message catalogue by category, timing, diagnostics, verification mapping and the register of open items `HLP-OPEN-001..020`. No frame layout, message code, field layout or timing value is defined yet. |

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
| [RPN-PS](PS.md) | The bus protocol; generic records reused on the link (`PS-DATA-INPUT`) |

The link protocol is independent of RPN-PS: its version is separate from the PS wire
version, and a change to either never forces a change to the other (`SRS-LINK-001`).
This document refers to PS definitions where the link carries the same data; it never
redefines them.

Normative language and the F/D classification follow
[RPN-SRS section 1](SRS.md#1-purpose-and-interpretation). Identifiers `HLP-*` are never
reused.

**Statement status.** Because this is a skeleton, every table row carries a status:

| Mark | Meaning |
|---|---|
| E | Established: follows from an owner decision recorded in the SRS, SAD or ICD |
| P | Proposed: a `SAD-PRP-*` proposal or a proposal of this document, to be confirmed |
| O | Open: listed in section 11; no implementation detail is implied |

Terms: **AP** is the application processor and **NC** the network controller, both as
defined in the SRS glossary.

## 2. HLP-PROFILE: scope and roles

| Item | Statement | Status |
|---|---|---|
| Participants | Exactly two endpoints, the AP and the NC, point to point on the hub board | E (`ICD-LINK-001`) |
| Transfer initiator | The AP, as SPI master, starts every transfer; the NC requests a transfer with DATA_READY | P (`SAD-PRP-003`) |
| Authority for peripherals and intent | AP: devices, controller state, player assignment, route intent, approvals, user data | E (`SAD-068`) |
| Authority for live network state | NC: owner, armed state, generation, installed routes, roster, automatic selection, lease | E (`SAD-068`) |
| Safety | The NC enforces every ownership and safety rule of `SAD-OWN-001` whatever the AP sends; no link message can bypass them | E (`SAD-068`, SAD section 10) |
| Version | One link protocol version (major, minor), negotiated before any other exchange | E (`SAD-LINK-011`); numbering O (`HLP-OPEN-001`) |
| Byte order, integer encoding, reserved fields | Not yet defined; the PS conventions (`PS-PROFILE`) are the reference candidate | O (`HLP-OPEN-002`) |
| Limits | Maximum message size, maximum messages per transfer, maximum outstanding commands | O (`HLP-OPEN-003`) |

## 3. HLP-PHY: use of the physical layer

The electrical boundary is `ICD-LINK-001`. This section states only how the protocol
uses its signals.

| Signal | Protocol use | Status |
|---|---|---|
| SCK, MOSI, MISO, CS | Carry link transfers; AP master, NC slave on its hardware SPI controller with DMA, about 8 MHz initially | P (`SAD-PRP-003`); clock and slave implementation O (`HLP-OPEN-004`) |
| DATA_READY (NC to AP) | Asserted by the NC when it holds data for the AP (feedback, status change, diagnostics, command reply, heartbeat); the AP answers with a transfer. Assertion and release rules, and whether it is level or edge signalled, are open | E (purpose, `SAD-LINK-013`); rules O (`HLP-OPEN-005`) |
| NC_RESET (AP to NC) | Lets the AP reset the NC; never asserted while the AP is unpowered, in reset or booting. When the AP may assert it is open | E (wiring, `ICD-LINK-001`); use O (`HLP-OPEN-006`) |
| UART (TX, RX) | Present; purpose open (for example a console or a fallback channel). Not used by this protocol until decided | O (`HLP-OPEN-007`) |

**Chip-select framing.** The NC's PL022 slave in Motorola format with CPHA = 0 treats
chip-select deassertion as the boundary of each data word (`ICD-LINK-001`). Whether one
link transfer maps to one chip-select assertion depends on that investigation
(`HLP-OPEN-004`).

## 4. HLP-FRAME: transfer and message structure

A **transfer** is one SPI transaction started by the AP. A **message** is one protocol
unit inside a transfer. Whether a transfer carries one or several messages, and whether
both directions carry messages in the same transfer (full duplex), are open
(`HLP-OPEN-008`).

Every message carries the following information. Field order, sizes and encoding are
open (`HLP-OPEN-009`).

| Information | Purpose | Status |
|---|---|---|
| Message type | Identifies the message of section 7 | E (implied by section 7); codes O |
| Length | Bounds parsing | E (bounded messages, `SRS-REL-001`) |
| Sequence number | Detects loss, duplication and reordering per direction (`SRS-LINK-004`) | E; width and wrap rule O (`HLP-OPEN-010`) |
| Integrity check | Detects corruption (`SRS-LINK-004`); CRC-32C proposed, shared with the bus codec | E; algorithm P (`SAD-PRP-009`) |
| Payload | Message-specific content | Per section 7 |

| ID | Class | Requirement |
|---|---|---|
| HLP-FRM-001 | D | A message whose length, type, sequence number or integrity check is invalid shall be discarded without any partial effect and counted (section 9) (`SRS-LINK-004`). |
| HLP-FRM-002 | D | An idle transfer slot (no message to send in one direction) shall be distinguishable from a message without relying on the integrity check alone. The encoding is open (`HLP-OPEN-009`). |
| HLP-FRM-003 | D | All link buffers shall be statically bounded on the NC (`AFS-004`); the NC shall never wait on the link in its bus-timing paths (`SRS-LINK-007`). |

## 5. HLP-TRANSACTION: transfer model

| ID | Class | Requirement | Status |
|---|---|---|---|
| HLP-TRN-001 | F | The AP shall start a transfer promptly when a new complete controller state is ready, when it has a command or heartbeat to send, and when DATA_READY is asserted; it shall not poll periodically without cause (`SRS-LINK-002`, `SAD-LINK-013`). | E |
| HLP-TRN-002 | F | Controller-state messages shall have priority over every other category at both endpoints (`SAD-LINK-001`). How priority is realised (separate transfers, ordering within a transfer, preemption of large transfers) is open. | E; mechanism O (`HLP-OPEN-011`) |
| HLP-TRN-003 | F | Controller-state messages are idempotent and never acknowledged or retried: each carries a complete state, so the next message repairs a lost one (`SAD-LINK-012`). | E |
| HLP-TRN-004 | D | Configuration commands and management operations that change state shall have a defined acknowledgement, retry and duplicate rule, so that a lost reply never causes a command to be applied twice or reported falsely. The rule is open. | E (need); rule O (`HLP-OPEN-012`) |
| HLP-TRN-005 | D | Flow control shall prevent either endpoint from overrunning the other's bounded buffers, notably during management transfers. The mechanism is open. | E (need); mechanism O (`HLP-OPEN-013`) |
| HLP-TRN-006 | D | A management transfer shall never delay a controller-state message by more than a bounded amount, set with the latency budget of section 8. | E (need); bound O (`HLP-OPEN-016`) |

## 6. HLP-STATE: link states, start-up and loss

Each endpoint keeps a link state. The names below are provisional; the transitions
marked E follow from established decisions.

```text
              power-on / reset of this endpoint
                          |
                          v
     +----------->  LINK_DOWN  -- valid message from peer --> NEGOTIATING
     |                                                           |
     |                        common major version               |
     |                 UP  <-------------------------------------+
     |                 |          no common major version
     |                 |          -> INCOMPATIBLE (report, accept nothing else)
     |                 |
     |   heartbeat or valid message missing for the detection bound
     +---  LOST  <-----+
```

| ID | Class | Requirement | Status |
|---|---|---|---|
| HLP-STA-001 | F | After either endpoint starts, version negotiation shall precede every other exchange; without a common major version neither endpoint accepts controller state or commands, and each reports the mismatch (`SRS-LINK-001`, `SAD-LINK-011`). | E |
| HLP-STA-002 | F | On entering UP after an AP restart, the AP shall read the NC's live network state (owner, armed state, generation, routes, roster, automatic-selection setting) and adopt it; it shall change that state only by new requests (`SAD-068`). | E |
| HLP-STA-003 | F | Both endpoints shall send heartbeats; each shall detect loss of the other within a bounded time and report it (`SRS-LINK-005`). Heartbeat period and detection bound are open. | E; values O (`HLP-OPEN-014`, `SAD-OPEN-007`) |
| HLP-STA-004 | F | On loss of the AP, the NC applies `SAD-057`: it keeps the current owner armed, sends neutral records for every route, selects or arms no new owner, accepts no configuration change, and discards feedback events with a diagnostic. When the link returns to UP and fresh complete states arrive, routes resume in place without re-arming (`SRS-REL-003`). | E |
| HLP-STA-005 | F | On loss of the NC, the AP stops every feedback effect on physical devices and shows the fault (`SRS-LINK-005`, `SAD-FB-001`). | E |
| HLP-STA-006 | D | The NC shall keep its link pins as inputs until its link endpoint is initialised, so a booting NC never starts or corrupts a transfer (`ICD-LINK-001`). | E |
| HLP-STA-007 | D | An NC reset (by NC_RESET, watchdog or power) is seen by the AP as loss followed by a new negotiation; the NC passes through BOOT_GUARD on the bus (`SAD-OWN-001`). Whether the NC reports a reset cause in negotiation is open. | E; reset cause O (`HLP-OPEN-015`) |

## 7. HLP-MSG: message catalogue

Message codes, field layouts and sizes are not yet assigned (`HLP-OPEN-009`). Each
category lists the information its messages shall carry; "initial" categories were set
by the project owner, "derived" categories are needed for existing requirements
(SAD section 11).

| Category | Direction | Basis | Section |
|---|---|---|---|
| Version negotiation | Both | Initial | 7.1 |
| Controller state | AP to NC | Initial | 7.2 |
| Device connection | AP to NC | Initial | 7.3 |
| Configuration commands and replies | AP to NC, replies NC to AP | Initial | 7.4 |
| Network status and diagnostics | NC to AP | Initial | 7.5 |
| Heartbeat | Both | Initial | 7.6 |
| Feedback | NC to AP | Derived (`SRS-OWN-011`, `SRS-OWN-015`) | 7.7 |
| Management transfers | Both | Derived (`SRS-CFG-004`, `SRS-NET-015`, `SRS-UI-007`, `SRS-UPD-005`, `SRS-UPD-006`) | 7.8 |

### 7.1 Version negotiation

| Information | Status |
|---|---|
| Link protocol version (major, minor) supported by the sender | E |
| Sender role (AP or NC) and software version | P |
| Optional capabilities of the sender (for example maximum message size, supported management operations) | P; list O (`HLP-OPEN-003`) |
| NC only: PS wire version and the NC's hardware ID (CAPS kind 2 form, for update matching) | P |

### 7.2 HLP-DATA-STATE: controller state

| Information | Status |
|---|---|
| Player index (0..3) for each state carried; one or several players per message | E (players, `PS-PROFILE`); grouping O (`HLP-OPEN-017`) |
| Device present or absent; absent means the NC sends a neutral record (`SAD-010`) | P (`SAD-PRP-007`) |
| One generic record per player in a record kind of `PS-DATA-INPUT` (pad, pad with pressure, pointer counters, keyboard), so the NC forwards it without re-normalising and pointer motion survives a lost message | P (`SAD-PRP-007`) |
| Binding reference (which device and binding the state belongs to), so the NC can reject a state from a superseded binding | O (`HLP-OPEN-018`) |
| AP timestamp for latency measurement (`SRS-PERF-007`) | P |

| ID | Class | Requirement | Status |
|---|---|---|---|
| HLP-STS-001 | F | Every controller-state message carries the complete current state of each player concerned, never individual control transitions (`SRS-LINK-002`). | E |
| HLP-STS-002 | F | The NC keeps the newest valid state per player and selects it at each 1 ms bus boundary; states arriving within one cycle are coalesced to the newest (`SAD-SCHED-001`). | E |

### 7.3 Device connection

| Information | Status |
|---|---|
| Player, event (connected, disconnected, replaced) | E (`SRS-LINK-003`) |
| Capabilities needed for route validation: controls supplied (source masks), record kind, pressure and feedback paths | E (`SAD-033`, `SAD-MAP-001`); encoding O |
| Device identity for display and approvals (VID, PID, serial number where present; transport USB or Bluetooth) | P |

### 7.4 Configuration commands and replies

Commands from the AP express intent; the NC validates and executes them (`SAD-068`).
Every command has a reply with a result; result codes are open (`HLP-OPEN-019`).

| Command | Effect at the NC | Status |
|---|---|---|
| Select owner, release owner | Runs the `SAD-OWN-001` transition engine | E |
| Set player assignment and route intent (mapping, source masks, approvals per route) | Configures ROUTES or ROUTES_AMEND on the bus as the state requires | E |
| Set automatic selection on or off | Stored in the NC configuration store (`SAD-068`) | E |
| Set adapter user option | OPTION on the bus (`SRS-UI-007`) | E |
| Roster: add adapter, discover unknown adapters, remove member | Commissioning and enumeration (`SRS-NET-011`, `SRS-NET-012`) | E |
| Read live network state | Used after AP restart (HLP-STA-002) | E |
| Reset NC (soft) | Alternative to NC_RESET | O (`HLP-OPEN-006`) |

### 7.5 Network status and diagnostics

| Information | Status |
|---|---|
| Live network state: owner, armed state, generation, installed routes | E (`SAD-068`) |
| Roster and per-node state and activity (active, inactive, unknown, offline) | E |
| Adapter descriptors from CAPS (ports, peripherals, mappings, options, storage resources) | E |
| STATUS and DIAGNOSTICS counters per node; bus error counters; NC last fault | E (`SRS-NET-007`) |
| Link counters of section 9 | E |
| Change notification (NC asserts DATA_READY on change) versus read on request | E (DATA_READY); policy O (`HLP-OPEN-005`) |

### 7.6 Heartbeat

| Information | Status |
|---|---|
| Sender state summary (AP: services healthy; NC: link state, owner and armed state) | P |
| Period and detection bound | O (`HLP-OPEN-014`, `SAD-OPEN-007`) |

A controller-state or other valid message may count as a heartbeat; whether it does is
open (`HLP-OPEN-014`).

### 7.7 Feedback

| Information | Status |
|---|---|
| Validated feedback event: player, port, generation, kind (rumble, constant force, spring, damper, keyboard LEDs), values, duration | E (`SAD-FB-001`, `PS-SVC-FEEDBACK`) |
| Revoke, expiry and owner-change notices, so the AP stops effects locally | E (`SAD-FB-001`) |
| Coalescing per route and kind when the AP is slow; overflow counted | E (`SAD-FB-001`); bound O |

### 7.8 Management transfers

| Operation | Direction of data | Status |
|---|---|---|
| PROMPT to an adapter display (remapping, options) | AP to NC | E (`SRS-NET-015`) |
| Accessory image import and export, live export (`SAD-036`) | Both | E |
| Adapter configuration import and export | Both | E |
| Adapter firmware update from the USB drive | AP to NC | E |
| NC firmware update with the `SAD-030` profile; activation needs the recovery button | AP to NC | E (`SAD-070`) |
| Diagnostic snapshot for the USB drive | NC to AP | E |
| Console names of controls and options supplied by adapters, for the hub touchscreen | NC to AP | E (`SAD-045`); depends on a PS extension (`SAD-OPEN-016`) |

Chunk size, resumption after a lost chunk, and how a long transfer yields to controller
state are open (`HLP-OPEN-013`, `HLP-OPEN-016`).

## 8. HLP-TIMING

| Quantity | Requirement | Status |
|---|---|---|
| Controller-state latency | From a complete state at the AP to its availability at the NC: part of the 1 ms hub-processing target of `SRS-PERF-004` (USB devices), measured with `SRS-PERF-007` | E (budget); value O (`HLP-OPEN-016`, `SAD-PROTO-004`) |
| Effect on the bus | Link activity never delays a bus input slot or bus response deadline (`SRS-LINK-007`) | E |
| DATA_READY to transfer start | Bounded by the AP's interrupt latency; measured | O (`HLP-OPEN-016`) |
| Heartbeat period, loss-detection bound | Set from fault-injection tests | O (`HLP-OPEN-014`) |
| Command reply timeout | Per command class | O (`HLP-OPEN-012`) |

## 9. HLP-DIAG: link diagnostics

Each endpoint keeps bounded counters, readable by the AP and shown on the UI Network
screen (`SAD-UI-001`):

| Counter | Status |
|---|---|
| Messages discarded for integrity failure | E (`SRS-LINK-004`) |
| Sequence gaps, duplicates and reorderings detected | E (`SRS-LINK-004`) |
| Malformed messages (length, type) | E |
| Version-negotiation failures | E |
| Heartbeat losses and link recoveries | E (`SRS-LINK-005`) |
| Coalesced or dropped feedback events | E (`SAD-FB-001`) |
| Flow-control stalls | O (depends on `HLP-OPEN-013`) |

## 10. Verification

| ID | Verifies | Method and acceptance evidence | SRS entry |
|---|---|---|---|
| HLP-V-001 | Sections 4 and 5, `SRS-LINK-002..004` | T/F: injected loss, duplication, reordering and corruption of each message category, each detected, counted and without partial effect; controller state never retried; commands applied exactly once under lost replies | SRS-V-017 |
| HLP-V-002 | Section 6, `SRS-LINK-001`, `SRS-LINK-005`, `SRS-REL-003` | T/F: negotiation with matching and mismatching versions; AP restart with an owner armed adopts the live state; loss of each endpoint detected within the bound; NC behaviour of HLP-STA-004 | SRS-V-016, SRS-V-017 |
| HLP-V-003 | Section 8, `SRS-LINK-007` | H: controller-state latency distribution; bus slots and response deadlines unaffected at maximum link traffic (`ICD-VER-032`, `ICD-VER-033`) | SRS-V-007, SRS-V-017 |
| HLP-V-004 | Section 7 | T: every message type exercised against a host simulation of the NC (`AFS-051`) and against the message vectors of appendix A | SRS-V-017 |

## 11. Open items

These refine `SAD-OPEN-009` (protocol content) and `SAD-OPEN-010` (physical layer), and
link to other SAD open decisions where they overlap. Each blocks the implementation of
the link endpoint concerned.

| ID | Open item | Related |
|---|---|---|
| HLP-OPEN-001 | Link version numbering and compatibility rule between minor versions | `SAD-LINK-011` |
| HLP-OPEN-002 | Encoding conventions (byte order, integer types, reserved fields); PS conventions as candidate | `PS-PROFILE` |
| HLP-OPEN-003 | Limits: maximum message size, messages per transfer, outstanding commands; capability exchange | - |
| HLP-OPEN-004 | SPI clock, hardware PL022 slave versus PIO slave, chip-select framing | `SAD-OPEN-010`, `SAD-PROTO-004` |
| HLP-OPEN-005 | DATA_READY semantics (level or edge, assertion and release) and notification policy | `ICD-LINK-001` |
| HLP-OPEN-006 | When the AP may assert NC_RESET; whether a soft reset command exists | `SAD-OPEN-010` |
| HLP-OPEN-007 | Purpose of the UART pair | `SAD-OPEN-010` |
| HLP-OPEN-008 | One or several messages per transfer; full-duplex use | `SAD-OPEN-009` |
| HLP-OPEN-009 | Message header layout, message codes, idle encoding and payload layouts | `SAD-OPEN-009` |
| HLP-OPEN-010 | Sequence-number width, scope (per direction or per category) and wrap rule | `SRS-LINK-004` |
| HLP-OPEN-011 | Priority mechanism for controller state | `SAD-LINK-001` |
| HLP-OPEN-012 | Acknowledgement, retry, duplicate and timeout rules for commands | `SAD-OPEN-009` |
| HLP-OPEN-013 | Flow control and chunking of management transfers | `SAD-OPEN-009` |
| HLP-OPEN-014 | Heartbeat period, detection bound and whether other messages count as heartbeats | `SAD-OPEN-007`, `SAD-PROTO-006` |
| HLP-OPEN-015 | NC reset-cause reporting | - |
| HLP-OPEN-016 | Link latency allocation inside the 1 ms hub-processing target; bound on delay of controller state by management traffic | `SAD-066`, `SAD-PROTO-004`, `SAD-PROTO-005` |
| HLP-OPEN-017 | One player or several players per controller-state message | `SAD-PRP-007` |
| HLP-OPEN-018 | Binding reference in controller state | `SAD-010`, `SAD-033` |
| HLP-OPEN-019 | Result and error codes for command replies; alignment with PS-STATUS | `PS-TRANSACTION` |
| HLP-OPEN-020 | Message vectors (appendix A) | `PS-VECTORS` as the model |

## Appendix A - HLP-VECTORS: message vectors

To be produced once the frame and message layouts are defined (`HLP-OPEN-020`), in the
form of `PS-VECTORS`: for each message type, the field values, the encoded bytes and the
integrity-check value, recomputed independently of the text.

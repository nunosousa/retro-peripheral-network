# Software Architecture Description

| Control field | Value |
|---|---|
| Document ID | RPN-SAD |
| Revision | 0.3 |
| Status | Draft for review - architecture revision (Controller Hub) |
| Date | 2026-12-18 |
| Companion documents | [RPN-SRS](SRS.md), [RPN-ICD](ICD.md), [RPN-PS](PS.md), [RPN-AFS](AFS.md), [RPN-HLP](HLP.md) |

| Revision | Change history |
|---|---|
| 0.1 | Architecture review, decision register, safe ownership, framework boundaries and scheduling model. |
| 0.1 (2026-11-18) | Correction cycle: RP2350 platform, document-authority, hardware-isolation, port-scope and USB decisions registered; persistent addresses, per-profile neutralisation bound, multi-processor adapters, controller-coverage matrix, console comparison, scheduler admission rule and feedback cadence added. |
| 0.1 (2026-11-18) | Line rate 2 Mbit/s (trunk under 5 m); display lowest-priority scheduling rule; full duplex considered and not adopted. |
| 0.1 (2026-11-18) | Peripherals outside the generic model catalogued in SAD-MAP-003 with register entries. |
| 0.1 (2026-11-18) | Memory-card accessory storage: register entries, SAD-PERSIST-001 accessory paragraph, SAD-MAP-003 narrowed. |
| 0.1 (2026-11-18) | Two-bank layout and shared SPI bus for accessory storage. |
| 0.1 (2026-11-18) | Emulated memory-card contents in external FRAM (register and SAD-PERSIST-001). |
| 0.1 (2026-11-18) | Memory-card scope set to controller-port accessories; three register entries withdrawn; SAD-MAP-003 row replaced. |
| 0.1 (2026-11-24) | Player count raised from two to four: neutral record for a removed device, idle pad on unrouted ports, multitaps inside the adapter, Original Xbox four USB device ports; hub states, removal handling, SAD-ADAPT-001 and SAD-MAP-003 updated. |
| 0.1 (2026-11-25) | Document-authority entry reworded to drop an obsolete cross-reference; no requirement changed. |
| 0.2 (2026-11-27) | Specification baseline: section 2 becomes design rationale; section 3 becomes the design-decision register, renumbered SAD-001 to SAD-053 (every SAD-D, SAD-P, SAD-O and SAD-F identifier withdrawn); 1 ms scheduling at 8 Mbit/s; HID subset and acceptance corpus (SAD-MAP-001); full peripheral coverage (SAD-MAP-002); pointers, keyboards, wheels and pressure (SAD-MAP-003); hub user interface (SAD-UI-001) and adapter display (SAD-DISP-001); route amendment, late join and the activity rule (SAD-OWN-001); force feedback and keyboard LEDs (SAD-FB-001); node configuration store, live export, USB drive and update profile (SAD-PERSIST-001); framework contracts moved to RPN-AFS; development sequence removed. |
| 0.3 (2026-12-11) | Architecture revision, Controller Hub: RPN organised as two subsystems, the RPN Core and the Controller Hub (section 1); the hub split into a Raspberry Pi CM4 application processor and an RP2350 network controller joined by the hub link (`SAD-COMP-HUB`, `SAD-LINK-001`); rationale SAD-R-013 to SAD-R-016 and decisions SAD-054 to SAD-066 added; SAD-020 and SAD-046 withdrawn; SAD-001, 004, 018, 022, 027, 029, 030, 047, 048 and 049 revised; register of proposed implementations `SAD-PRP-001..010`; touchscreen interface (`SAD-UI-001`); Bluetooth input and device-specific handlers (`SAD-MAP-001`); ownership allocation, scheduling, feedback, persistence and trust updated for the two-processor hub; open engineering decisions `SAD-OPEN-001..021` and prototyping register `SAD-PROTO-001..009` (section 12); revision-impact appendix A. |
| 0.3 (2026-12-11) | Project owner decisions on the revision: hub supply upgraded to a 12 V barrel jack or a USB-C Power Delivery input (`SAD-049`); hub-link categories needed by existing requirements accepted; relaxed timing for Bluetooth input (`SAD-067`, `SAD-OPEN-006` closed); the hub UI is required for setup and the network controller keeps the current owner with neutral input on every port when the application processor is lost (`SAD-057`, `SAD-062`; `SAD-OPEN-008` closed, `SAD-PRP-010` adopted); allocation recommendation recorded (`SAD-PRP-004`, `SAD-PRP-011`, `SAD-OPEN-015`). |
| 0.3 (2026-12-11) | Project owner answers to the open decisions: allocation adopted (`SAD-068`; `SAD-PRP-004`, 005 and 011 adopted, `SAD-OPEN-015` closed); 12 V DC barrel-jack supply (`SAD-049`); PCIe USB host with four ports, native USB port as service port (`SAD-059`); trimmed Raspberry Pi OS Lite with Wi-Fi disabled (`SAD-055`); read-only A/B system images, atomic configuration commits and USB-boot recovery (`SAD-069`); network-controller update over the hub link (`SAD-070`); hub-link reset line and UART (`SAD-OPEN-010`); hub-link protocol in a separate RPN-HLP document (`SAD-LINK-010`); Bluetooth pairing window (`SAD-060`); console names allowed on the hub touchscreen when supplied by the adapter (`SAD-045`); battery-backed real-time clock (`SAD-071`); no status indicators (`SAD-072`); 5-inch Touch Display 2 (`SAD-061`, `SAD-PRP-001` adopted); external antenna; `SAD-OPEN-001`, 011, 015, 017, 018 and 019 closed and 003, 009, 010, 012, 013, 014, 016 and 021 narrowed. |
| 0.3 (2026-12-12) | RPN-HLP (hub link protocol, skeleton) added to the companion documents; `SAD-LINK-010` points to it. |
| 0.3 (2026-12-16) | Project owner answers to the remaining open decisions: input-path scheduling (`SAD-073`); hub-link heartbeat 10 ms and loss detection 50 ms (`SAD-074`); hub-link physical layer (`SAD-075`, `SAD-PRP-003` adopted); VIA VL805 USB host controller (`SAD-059`); 12 V 3 A supply on a 5.5 x 2.1 mm centre-positive jack (`SAD-049`); BlueZ with the kernel HID drivers and no project-specific handlers (`SAD-022`, `SAD-060`); pairing method and Linux hardening (`SAD-055`, `SAD-060`); SWUpdate with SHA-256 and a 20 s boot target (`SAD-069`); console names through PS CAPS kind 6, wire version 1.1 (`SAD-045`); fan cooling and an externally accessible service port (`SAD-076`); platform registers recorded; RPN-HLP layouts drafted. `SAD-OPEN-002`, 003, 004, 007, 010, 012, 013, 014, 016 and 020 closed; 005, 009 and 021 narrowed. |
| 0.3 (2026-12-16) | Project logo: the touchscreen shows it while the UI starts (`SAD-UI-001`). |
| 0.3 (2026-12-17) | Project owner conclusions on the last open points: link allocation of 0.3 ms in normal gameplay, relaxed to 0.6 ms while a management transfer runs (`SAD-077`); RPN-HLP layouts confirmed and detailed, `SAD-PRP-007` and `SAD-PRP-009` adopted, vectors added (`SAD-OPEN-009` closed); Bluetooth reference devices added to the acceptance corpus (`SAD-MAP-001`, `SAD-OPEN-005` closed); hub mechanical baseline proposed (`SAD-PRP-012`), refined in the mechanical design (`SAD-OPEN-021`). |
| 0.3 (2026-12-18) | REVIEW-002 correction cycle (owner dispositions of 2026-12-18): new decisions `SAD-078` (per-player source freshness, RR-002-01), `SAD-079` (AP loss during an ownership transition, RR-002-03) and `SAD-080` (management-operation lifecycle, RR-002-09); `SAD-075` amended by the owner: NC_RESET only on a confirmed UI request, never automatic (RR-002-02); `SAD-047` and `SAD-059` amended by the owner: a USB drive uses a free port only if one is available, four input devices take priority (RR-002-11), and the VL805 is selected pending primary evidence (RR-002-16); `SAD-069` amended with the start-up milestone, eMMC layout, trial-boot commit and rollback rules (RR-002-18) and USB-boot selection by the service port (RR-002-14); `SAD-013`, `SAD-026`, `SAD-050`, `SAD-057`, `SAD-070`, `SAD-077` and `SAD-PRP-008` amended (RR-002-10/25/04/01/08/05/25); feedback output fence (section 7, RR-002-22); Bluetooth fixtures, output capability and representation limits (`SAD-MAP-001`, `SAD-MAP-003`, RR-002-20); section 10 and the section 11 STATE reference updated (RR-002-01, RR-002-24); `SAD-PROTO-004` and `SAD-PROTO-008` extended. |

## 1. Architecture intent

RPN is organised as two subsystems with one defined interface between them (`SAD-054`):

- the **RPN Core**, the embedded, distributed peripheral network: the RS-485 bus and
  the wire protocol of [RPN-PS](PS.md), the console adapters and their console-specific
  peripheral interfaces, and the bus-master node that distributes controller input to
  the adapters. Every RPN Core processor is an RP2350 (`SAD-004`). The RPN Core does not
  depend on Linux, on any general-purpose operating system, on the Raspberry Pi or on the
  technology used by the Controller Hub;
- the **RPN Controller Hub** (the hub), the central system that acquires user input
  from physical peripherals over USB and Bluetooth, manages those peripherals,
  normalises their input, holds controller profiles and player assignment, provides
  the touchscreen user interface and supplies normalised controller state to the RPN
  Core.

The intent of the RPN Core is unchanged: the hub models four players; each console
adapter models one console's peripheral ecosystem; the network carries generic state
and management operations, not console bit-level transactions; console response timing
is satisfied entirely from adapter-local state. The revision adds one principle: Linux
is kept out of the network's real-time communication domain.

Classification F/D follows [RPN-SRS](SRS.md#1-purpose-and-interpretation). The
adapter software contracts are specified in [RPN-AFS](AFS.md).

### 1.1 System-level architecture

The hub contains two processing components. The **application processor** is a
Raspberry Pi Compute Module 4 running an embedded Linux appliance (`SAD-055`). The
**network controller** is an RP2350 (`SAD-056`): physically part of the hub, it is the
RPN Core's bus master (address 0) and runs the embedded RPN implementation. The
subsystem boundary is therefore the **hub link** between the two processors
(`SAD-063`, section 11): everything above it is Controller Hub function in the Linux
domain; everything below it is RPN Core function in the real-time embedded domain.

```text
                 +------------------- Controller Hub (one unit) --------------------+
 USB devices --->| APPLICATION PROCESSOR: Raspberry Pi CM4, embedded Linux          |
 (ICD-USB-001)   |   USB host, Bluetooth Classic/BLE peripheral management          |
 Bluetooth ----->|   normalisation, controller management, profiles, players        |
 (ICD-BT-001)    |   touchscreen UI, configuration (eMMC), diagnostics, USB drive   |
 Touch Display ->|                              [Controller Hub subsystem]          |
 (ICD-UI-001)    |            | hub link: SPI + data-ready (ICD-LINK-001)           |
 USB drive ----->| ===========+============== subsystem boundary ================== |
                 | NETWORK CONTROLLER: RP2350, bus address 0                        |
                 |   PS bus master, 1 ms scheduler, ownership and lease,            |
                 |   discovery, commissioning, status and diagnostics;              |
                 |   operates without the application processor  [RPN Core]         |
                 +-----------------------------+------------------------------------+
                                               | RS-485 8 Mbit/s, isolated
                                               | (ICD-NET-001, ICD-NET-002)
               +-------------------------------+---------------------- ...
               |                               |
      Adapter (RP2350, one node)        Adapter (RP2350)       up to 10 adapters
               | ICD-CON-001                   |                    [RPN Core]
        Original console                Original console
```

### 1.2 Subsystem responsibilities

| Subsystem | Responsibilities | Excluded |
|---|---|---|
| RPN Core | PS protocol and RS-485 bus management (`SAD-012`, `SAD-013`); communication between nodes; network timing, the 1 ms input cadence, ownership lease and guards (`SAD-015`, `SAD-OWN-001`); node discovery, commissioning and enumeration (`SAD-014`, `SAD-035`); distribution of controller state to the owner adapter; console-specific peripheral interfaces, accessory storage and adapter displays (`SAD-COMP-ADAPTER`); network status and diagnostics | Linux or any general-purpose OS; USB or Bluetooth peripheral handling; any dependency on the Controller Hub's technology |
| Controller Hub | USB host and Bluetooth peripheral discovery, pairing, connection and reconnection; device-specific protocol handling where generic HID is insufficient; input normalisation, calibration and remapping; controller identity and status; controller profiles and player assignment; ownership and routing intent; feedback output to physical devices; touchscreen UI; USB-drive management; hub configuration and persistent storage; hub diagnostics and logging | Console-specific semantics (`SAD-001`); RS-485 timing; any role in the bus's real-time path |

### 1.3 Division of authority inside the hub

| Authority | Application processor (CM4) | Network controller (RP2350) |
|---|---|---|
| Peripherals | USB and Bluetooth discovery, pairing, connection, reconnection and removal | None |
| Controllers | Controller identity, configuration, profiles, normalisation, calibration, remapping | Holds the latest complete controller state per player as received |
| Players and routes | Player assignment; owner selection request; route intent (mapping, source controls, approvals) (`SAD-068`) | Executes route configuration, amendment, arm and revoke on the bus; validates against adapter CAPS |
| Network | Requests and displays only | RS-485 bus, network timing, lease and guards, node discovery, commissioning, diagnostics, distribution of controller state |
| Feedback | Translation to USB or Bluetooth HID output; binding validation | Polls adapters, validates session and generation, relays events |
| Persistence | Controller and UI data on eMMC (`SAD-068`) | Its configuration store (`SAD-027`) |
| Fault response | Restarts its own services; never a prerequisite for bus safety | Keeps the RPN Core safe and operating, and the current owner armed with neutral input, when the application processor fails (`SAD-057`) |

### 1.4 Status of statements

Every architectural statement in this document has one of three statuses:

| Status | Where recorded | Meaning |
|---|---|---|
| Established | Decision register (section 3), [RPN-SRS](SRS.md) | Owner decision; changes only through a register change |
| Proposed | Register of proposed implementations (section 3, `SAD-PRP-*`) | Preferred implementation; confirmed or replaced after the prototyping of section 12 |
| Open | Open decisions (section 12, `SAD-OPEN-*`) | Not decided; no implementation detail is implied |

## 2. Design rationale

| ID | Concern | Design response |
|---|---|---|
| SAD-R-001 | One MCU per adapter cannot serve every four-port, accessory and USB-device combination | One logical adapter may use multiple processors under one network node (`SAD-ADAPT-001`); the Original Xbox adapter uses one processor per emulated USB device port; per-annex resource tables under the 70 % rule |
| SAD-R-002 | A generic input model can leak console-specific mapping into the hub | Positional generic controls; mappings and virtual peripherals owned by the adapter; device and virtual descriptors separated; console names held only by the adapter, shown on its display and, when it supplies them, on the hub touchscreen (`SAD-045`) |
| SAD-R-003 | Broadcast discovery on half-duplex RS-485 can collide; CRC is not reliable arbitration | Commissioning of the single enabled node without its UID, and enumeration of unknown nodes by a presence signal that any number of nodes can send at once without corruption (`SAD-014`, `SAD-035`) |
| SAD-R-004 | "Active console" does not define exclusivity, particularly after lost acknowledgements | Explicit single-owner lease, generation fencing, boot guard and revoke-or-expire switching |
| SAD-R-005 | A player assignment is not an ownership grant | Routes configured while inhibited; arm is a separate operation; atomic multi-player snapshots; an armed amendment changes one route and never renews the lease |
| SAD-R-006 | A network storage service cannot satisfy console accessory deadlines | Local authoritative storage; import only in exclusive maintenance; export from a coherent local snapshot |
| SAD-R-007 | Service-oriented architecture can imply unnecessary RPC or a plug-in framework | Fixed bounded opcode groups plus a service bitmap and descriptors; no dynamic broker or runtime plug-ins |
| SAD-R-008 | Platform choice does not by itself establish USB-host capacity or flash-time isolation | RP2350 family for every RPN Core processor (`SAD-004`); USB and Bluetooth host on the hub's application processor (`SAD-059`, `SAD-060`); configuration and accessory data in external non-volatile parts that never stall execution; flash written only in maintenance |
| SAD-R-009 | A fast line rate does not by itself bound latency: turnaround and replies consume the cycle | 1 ms cycle with one INPUT and one other exchange, per-opcode timeout classes and deadline-based admission (`PS-TIMING`) |
| SAD-R-010 | Emulating accessory storage is not emulating the complete accessory | Each annex declares the accessory functions it presents (VMU storage and display; Controller Pak; Rumble Pak; vibration pack) |
| SAD-R-011 | A shared bus may join console grounds and supplies | Isolated transceiver at every node with its bus side on the hub-supplied NET_PWR (`SAD-021`, `SAD-025`) |
| SAD-R-012 | CRC, version negotiation and firmware recovery do not provide authentication | Physically trusted local bus, physical update enable, security boundaries stated explicitly (`SAD-030`) |
| SAD-R-013 | Modern peripheral management (USB high-speed hubs, Bluetooth Classic and BLE stacks, pairing, device-specific protocols) and a touchscreen UI exceed what a microcontroller hub can provide maintainably | A Linux application processor in the hub for peripherals, input processing and UI (`SAD-055`, `SAD-058`) |
| SAD-R-014 | A general-purpose OS has unbounded scheduling latency, long boot and complex failure modes that conflict with the 1 ms cadence and the 100 ms lease | Linux kept out of the real-time domain: an RP2350 network controller masters the bus and keeps the RPN Core operating without the application processor (`SAD-056`, `SAD-057`); the hub link carries complete states, so a late or lost update is superseded by the next (`SAD-063`) |
| SAD-R-015 | A slow or failed UI can delay or stop input if it shares the input path | UI in its own process outside the input path, never a prerequisite for controller operation (`SAD-062`, `SAD-064`) |
| SAD-R-016 | Radio interfaces enlarge the attack and interference surface of an installation that was physically trusted | Radios only on the application processor; the bus trust posture is unchanged and the hub link is the only path into the RPN Core; Wi-Fi is disabled and Bluetooth pairing is possible only in a window started from the UI (`SAD-055`, `SAD-060`) |

## 3. Design decisions

This register is the shared design-decision authority; other documents reference
it.

| ID | Class | Decision | Evidence |
|---|---|---|---|
| SAD-001 | F | The hub has no console-specific wire-protocol logic, in neither its application processor nor its network controller; adapters own console semantics | Component dependency review |
| SAD-002 | F | Four independent players (`SRS-SYS-002`); multiple powered consoles; one selected console owner | Ownership and multi-port tests |
| SAD-003 | D | Console timing and accessory I/O use local state, not bus round trips | Per-annex timing analysis |
| SAD-004 | F | Every RPN Core processor, the hub's network controller and every adapter processor, is an RP2350 family member (`SRS-HW-005`). The hub's application processor is the CM4 of `SAD-055` and is outside the RPN Core. An exception for an RPN Core processor requires documented evidence that the family cannot meet a named requirement, the project owner's approval and an entry in this register naming the node, scope and evidence; none exists | Per-annex resource tables; `ICD-HUB-001` |
| SAD-005 | D | Document authority: the ICD is the single electrical authority; its console annexes hold the per-console facts and section 8 the common capabilities and GPIO sizing | ICD section 8 and annexes |
| SAD-006 | D | No console-facing signal relies on MCU 5 V tolerance or internal pulls; voltage domain and drive type are fixed by each console connector module, identified to firmware, and firmware refuses a mismatching profile (`SRS-HW-006`, `ICD-CAP-003/004`) | ICD-VER-001..006, ICD-VER-015 |
| SAD-007 | D | Every annex declares a default idle peripheral identity and whether live identity change is allowed; the route selects mapping, not identity (`SRS-IN-011`) | Annex review |
| SAD-008 | D | Every annex declares `neutralisation_bound_us` (CAPS kind 4); hub drain and uncertain-transfer guards derive from the maximum over enrolled adapters; a profile that cannot meet the 1 ms global bound is not approved (`SRS-OWN-013`) | ICD-VER-016, PS-TIMING |
| SAD-009 | F | Memory accessory storage attached through the controller port (N64 Controller Pak, Dreamcast VMU) is the adapter's responsibility: one accessory per emulated port, authoritative local image, resources stated per annex (`SRS-STO-005..006`, `ICD-STO-001`) | ICD-VER-021, SRS-V-005 |
| SAD-010 | F | When the device of a routed player is removed, lost, or replaced and awaiting validation, the route stays and carries a neutral record (`SRS-IN-013`); the other players, the ownership generation and the lease are unaffected. A replacement the route cannot accept (`SAD-MAP-001`) leaves the record neutral until the route is amended (`SAD-033`) | Device removal and replacement tests in `SRS-V-002` |
| SAD-011 | F | An emulated port without an active device presents the annex's default idle peripheral identity with neutral controls (an idle pad), never an absent controller (`SRS-IN-014`) | Annex idle identity; `SRS-V-002` |
| SAD-012 | F | RS-485 at 8 Mbit/s, half-duplex, one master, up to 31 addresses, up to 10 adapters on a trunk under 5 m. Half duplex keeps the one-outstanding-request model and one isolated pair per node; the 1 ms cadence, not the line rate, dominates latency | ICD-VER-017, ICD-VER-020 |
| SAD-013 | F | Compact fixed services over COBS/CRC-32C framing; 192-byte payload bound, 183-byte storage chunk, 4096-byte configuration, 64-entry CAPS lists (1024 entries for kind 6 under PS minor 1, Short timeout class), partial frame dropped after 3 ms | Codec tests and the PS vector appendix |
| SAD-014 | F | Commissioning: the 128-bit vendor UID is held in a hard-locked OTP page and printed on a label; the hub's "add adapter" discovers the single node whose physical commissioning enable is asserted with DISCOVER_UID carrying an all-zero UID, assigns an address, which the adapter persists in its configuration store within the 10 ms ASSIGN completion window, and confirms the UID in HELLO. The enable is needed only for a first install, a UID mismatch or an address conflict | `PS-DISCOVERY` tests, SRS-V-013 |
| SAD-015 | F | 1 ms snapshots; per-opcode timeout classes; a non-input exchange is admitted only if its timeout path ends before the next input slot; feedback polled every 2 ms; status at least every 4 ms; 100 ms ownership lease; 110 ms reboot/uncertain-transfer guard | Cycle budget in PS-TIMING; SRS-V-007 |
| SAD-016 | F | One selected virtual peripheral per port, plus the memory accessory and sub-peripherals its annex declares; four routes at most; no fan-out | SRS-V-002 |
| SAD-017 | F | Storage import, configuration and update transfers only in exclusive maintenance; accessory export also from a live snapshot (`SAD-036`) | Quiescence, durability and recovery tests |
| SAD-018 | F | RPN Core processors use Arm Cortex-M33 cores only. RP2350A is the default part; RP2350B where an annex's GPIO budget needs it (Saturn, Mega Drive, N64, PlayStation 2, Dreamcast; ICD section 8.3); stacked-flash parts (RP2354A/B) are preferred; the hub network controller's part follows its resource table (`ICD-HUB-001`) | ICD-PLAT-001; annex resource tables |
| SAD-019 | F | An adapter emulates every native console port up to four (`SRS-SYS-009`); the Original Xbox adapter provides four USB device ports, one processor per port, with the port-0 processor as gateway owning the bus node (`SAD-ADAPT-001`) | Annex J |
| SAD-020 | - | Withdrawn in revision 0.3: the hub USB host on the RP2350's native controller behind a hub IC is superseded by the application-processor USB host (`SAD-059`) | - |
| SAD-021 | F | Power and isolation: every node, hub included, connects to the bus through an isolated RS-485 transceiver whose bus side is powered from NET_PWR; an adapter's console side is powered from its console, by the controller-port supply where the annex shows it suffices, otherwise by a pass-through of the console's own power source | ICD-VER-024, ICD-VER-026, ICD-VER-030 |
| SAD-022 | F | Input acceptance by descriptor parsing is the generic baseline: any device whose HID report descriptor, delivered over USB, Bluetooth Classic HID or Bluetooth LE HID over GATT, parses under the subset of `SAD-MAP-001` is accepted for input whatever its brand. Where generic HID is insufficient, a device-specific handler on the application processor may present a device through the same generic model; the handlers are the HID drivers of the Linux kernel in the application-processor image (for example those for common console gamepads), and the project writes no device-specific handlers of its own. A device that neither parses nor has a handler is not supported (`SRS-IN-012`) | Acceptance corpus, SRS-V-002 |
| SAD-023 | F | Accessory storage: external SPI FRAM per port on one shared SPI bus with serialised DMA-driven access; banks A and B, snapshot region S and a mirrored CRC-protected bank-select record; write-through; RAM only as a non-authoritative latency cache (`SRS-STO-008`, `SRS-STO-011`) | ICD-VER-021 |
| SAD-024 | F | Multitaps are emulated inside the adapter: each tap slot is a port (0..3) of the same adapter, so the hub, the routes and the wire need no tap knowledge; SNES Super Multitap, Sega Team Player, Saturn multitap, PlayStation multitap and PlayStation 2 multitap, each selectable against direct ports by a user option | ICD-VER-022 |
| SAD-025 | F | Harness: shielded RJ45 daisy chain with through-wired receptacles, 100 ohm Cat5e cable, NET_P/NET_N, NET_PWR and NET_REF pairs, shield at the hub; cables connected only with everything powered off (`ICD-NET-002`) | ICD-VER-024, ICD-VER-027 |
| SAD-026 | F | Each console's processor, PIO, USB and timing allocation is specified in its ICD annex and held within the 70 % resource rule. The rule applies to divisible resources: GPIO, DMA channels, PIO state machines, SRAM, flash, interrupt and CPU time. An indivisible controller instance (a PL011 UART, the USB controller) may be fully allocated when its allocation is fixed by design and no function needs a spare; each such instance is recorded as a named exception in its resource table (`ICD-CAP-014`, `ICD-HUB-001`, Annex J) | Annex resource tables |
| SAD-027 | F | Persistent media: each RPN Core node, the hub network controller included, keeps its address record (adapters), configuration and options in a dedicated I2C FRAM or EEPROM configuration store with mirrored CRC-protected records; firmware images in MCU flash slots written only in maintenance; accessory images in FRAM (`SAD-023`). The hub application processor keeps its persisted data on its eMMC (`SAD-068`, `SAD-069`) | ICD-VER-028, SRS-V-005 |
| SAD-028 | F | Activity: one rule for every adapter (`SRS-OWN-014`): ACTIVE with console power present and a valid poll within 100 ms, INACTIVE with console power absent, UNKNOWN otherwise; an enrolled adapter that is silent because unpowered counts as INACTIVE for automatic selection. Automatic selection is opt-in from the hub's local controls | SRS-V-003 |
| SAD-029 | F | Mapping, calibration and approvals: adapters advertise mapping IDs with their thresholds, dead zones and hysteresis; the hub's application processor adds a free per-device remapping layer and a user calibration routine, both stored in the hub; lossy mappings are approved once per device, route and mapping on the hub display; fight sticks use the same latency bounds as every device class | SRS-V-010, SRS-V-011 |
| SAD-030 | F | Update profile and security posture: every RPN Core processor, the hub network controller included, uses an integrity-checked update with an image header (target hardware ID, version, length, SHA-256), A/B slots, verification, activation only with the physical update enable, trial boot with automatic rollback and recovery over SWD; no signatures, no secure boot, no OTP keys; the bus is physically trusted with no authentication or encryption (`SAD-PERSIST-001`, section 10). The application processor's software update and recovery follow `SAD-069` | SRS-V-012, SRS-V-013 |
| SAD-031 | F | Adapter processing budget: a complete four-record INPUT is validated, mapped and installed and the response started within 100 us of the request's last stop bit (`SRS-PERF-006`); mapping runs from RAM-resident tables on the core that does not run console timing | SRS-V-006 |
| SAD-032 | F | Storage resources carry a port binding in CAPS kind 1 (port or device-wide), so the hub labels files and menus "port n memory" without console knowledge | PS-SVC-STORAGE |
| SAD-033 | F | Late join and amendment: ROUTES configures a route for every emulated port, each assigned to a player, with a device or not; a route without a device takes its required controls as source and carries a neutral record; a device bound later resumes in place if it supplies them; otherwise, or to change mapping, source controls or player, the hub amends that one route while armed (ROUTES_AMEND), which neutralises only that port and never renews the lease | SRS-V-002 |
| SAD-034 | F | Tap models: SNES Super Multitap on connector 2; Sega Team Player on connector 1; Saturn multitap on connector 1 with slots 1 to 4; PlayStation multitap on connector 1 or 2; PlayStation 2 multitap on connector 1 and memory-card slot 1 (ICD annexes B, C, D, H, I) | ICD-VER-022 |
| SAD-035 | F | Unknown-node enumeration: the hub finds unassigned nodes by a binary search over UID prefixes with ENUMERATE, which every matching unassigned node answers with the same constant presence level, then reads boot ID and assigns the address of each found UID by DISCOVER_UID and ASSIGN_UID | ICD-VER-029, SRS-V-013 |
| SAD-036 | F | Live export: a coherent snapshot of an accessory, built in FRAM region S while the console's storage interface is idle, is exported by STORAGE reads admitted in the cycle's management slot, also while the console is the armed owner | SRS-V-015 |
| SAD-037 | F | The adapter software framework contracts are specified in RPN-AFS | RPN-AFS review |
| SAD-038 | F | Pressure-sensitive buttons: INPUT record kind 1 carries 8-bit pressure for twelve generic positions; a binary source maps to full or zero pressure under an approved lossy mapping | SRS-V-011 |
| SAD-039 | F | Pointers: INPUT record kind 2 carries running X, Y and wheel counters, never per-cycle deltas, so a lost INPUT loses no motion | SRS-V-011 |
| SAD-040 | F | Keyboards: INPUT record kind 3 carries modifiers and up to six HID keyboard usages; console keyboard LEDs return as feedback kind 5 | SRS-V-011 |
| SAD-041 | F | Force feedback: feedback kinds constant force, spring and damper in addition to rumble, reduced by the hub to the bound device's HID Physical Interface Device effects | SRS-V-008 |
| SAD-042 | F | Compound accessories: the Dreamcast controller presents a VMU in expansion slot 1 and a vibration pack in slot 2 on every port | SRS-V-005 |
| SAD-043 | F | Wheels: steering axis 6, accelerator and brake on axes 4 and 5 under a wheel mapping (or the combined pedal axis 7), shift-up and shift-down buttons; no clutch | SRS-V-011 |
| SAD-044 | F | Digital left and right trigger buttons occupy `buttons` bits 16 and 17 | PS-DATA-INPUT |
| SAD-045 | F | Displays: the hub shows hub information in generic terms and may also show the console-specific names of controls and options that an adapter supplies, so the hub itself holds no console knowledge (`SAD-001`); each adapter's own display shows its state, routes and console-named mappings, user-option names, prompts and the Dreamcast VMU screens, which never cross the bus (`SAD-DISP-001`). Adapters supply names through PS CAPS kind 6, under PS wire minor 1 (`PS-PROFILE`); an adapter that supplies none leaves the hub in generic terms | SRS-V-010 |
| SAD-046 | - | Withdrawn in revision 0.3: the colour display with four buttons is superseded by the touchscreen interface (`SAD-061`) | - |
| SAD-047 | F | Management path: a USB flash drive on a free USB port of the hub's application processor, used only when a port is free, since the four ports serve input devices first (`SAD-059`) (every operation while no owner is armed; accessory export also while an owner is armed, at the lowest priority) carries accessory images, configurations, firmware images and diagnostic snapshots as files, driven from the hub UI (`SAD-PERSIST-001`) | SRS-V-015 |
| SAD-048 | F | Recovery and debug: three-pin SWD on every RPN Core processor, the hub network controller included, and a recovery input that starts the node in RECOVERY; debug stays enabled (`ICD-DBG-001`). Recovery of the application processor follows `SAD-069` | ICD-VER-023 |
| SAD-049 | F | Supplies: adapters powered from their consoles; no supply unit is specified by RPN. The hub is powered from an external 12 V DC supply rated 3 A (36 W) through a 5.5 x 2.1 mm centre-positive barrel jack; one 5 V buck converter inside the hub feeds its loads (`ICD-PWR-001`). The revision 0.2 5 V USB Type-C input is withdrawn | ICD-VER-025, ICD-VER-026 |
| SAD-050 | F | Multi-processor installation: whole-set validation precedes forwarding; installation is atomic per port; the gateway's bus response confirms validation and installation at the gateway only and never claims that another processor has installed a record; each processor confirms its own installation within the forwarding deadline the annex establishes by measurement, and a record not confirmed by then neutralises that port and raises fault 2, reported in the next STATUS; the annex bounds the skew between ports | SRS-V-002, Annex J |
| SAD-051 | F | Accessory and rumble selection: the N64 adapter presents Controller Pak, Rumble Pak or no accessory per port by user option (default Controller Pak); every console rumble source in scope is forwarded | SRS-V-005, SRS-V-008 |
| SAD-052 | F | Coverage: ten consoles, the virtual peripherals of `SAD-MAP-002`, every console revision with detachable controller ports | SRS-V-001 |
| SAD-053 | F | Extra console signals are used exactly where a presented peripheral or tap needs them: SNES Data2 and IOBit, Sega Team Player TR direction, PlayStation 2 memory-card slot (`ICD-CAP-020`) | ICD-VER-022 |
| SAD-054 | F | RPN comprises two subsystems, the RPN Core and the Controller Hub (section 1), with one defined interface between them, the hub link (`SAD-063`). The RPN Core's embedded implementation depends neither on Linux nor on the Raspberry Pi or any other Controller Hub technology | Component dependency review; SRS-V-001, SRS-V-016 |
| SAD-055 | F | The hub's application processor is a Raspberry Pi Compute Module 4 with 1 GB RAM, 8 GB eMMC and the wireless option (Wi-Fi and Bluetooth 5.0 with BLE). It runs a trimmed Raspberry Pi OS Lite image without a desktop, configured as an embedded appliance, not a general-purpose desktop computer (`SAD-069`). Bluetooth serves input devices only; Wi-Fi is disabled, since no RPN function uses it. The image runs no network services, has SSH disabled, shows no login prompt on the display, and has unused services removed | `ICD-PLAT-002`, `ICD-HUB-001` |
| SAD-056 | F | The hub's network controller is an RP2350 and the RPN Core's bus master (address 0). It is the authority for RPN network communication, RS-485 bus management, network timing (input cadence, lease and guards), node discovery, commissioning and diagnostics, and the distribution of controller state into RPN; it runs the RPN embedded protocol implementation, reusing RPN-AFS modules where applicable (`SAD-PRP-006`). Linux never sits in the bus's real-time path | SRS-V-004, SRS-V-007, SRS-V-016 |
| SAD-057 | F | Autonomy: the network controller keeps the RPN Core operating (bus scheduling, status scanning, lease and ownership safety, diagnostics) while the application processor is absent, booting, restarting, hung or faulty, and detects that loss by the hub-link heartbeat. On loss it keeps the current owner, if there is one, armed with its ownership generation and lease, and sends neutral records for every route, as for removed devices (`SAD-010`); it selects and arms no new owner and accepts no configuration change until the application processor returns; feedback events are still polled and acknowledged on the bus and discarded with a diagnostic. When the application processor returns and fresh complete states arrive, routes resume in place (`SAD-033`) without re-arming (`SRS-REL-003`). Loss is detected within 50 ms (`SAD-074`). A failed input source of one player is handled per player (`SAD-078`); a transition in progress at the loss is resolved by `SAD-079` | SRS-V-016 |
| SAD-058 | F | The application processor is the authority for USB and Bluetooth peripheral discovery, pairing, connection and reconnection, controller identity and configuration, input normalisation, calibration and remapping, controller profiles and player assignment; it also hosts the UI, the USB drive and the hub's controller-related persistent data | SRS-V-001, SRS-V-002 |
| SAD-059 | F | USB host: physical USB input devices and the USB flash drive connect to a USB host controller on the application processor's PCIe Gen 2 x1 lane, with four downstream ports, each with switched VBUS limited at 500 mA. The RP2350's USB controller is not used for input; the CM4's native USB 2.0 port is not used for input devices and serves as the service port for eMMC provisioning and recovery (`SAD-069`). The four ports serve input devices first: a USB flash drive uses a port only when one is free, and no external USB hub or further host port is provided or qualified (project owner, 2026-12-18). The controller is a VIA VL805 (four ports, as on the Raspberry Pi 4) with its own firmware EEPROM, selected pending primary evidence: VIA's revision-controlled datasheet and reference design, the standalone EEPROM image with its four-port configuration and its redistribution terms (`ICD-REF-001`); schematic and firmware procurement wait for that evidence, and if it or the terms cannot be obtained the controller selection returns to the project owner. Replaces `SAD-020` | ICD-USB-001, ICD-VER-018, ICD-VER-019 |
| SAD-060 | F | Bluetooth: Bluetooth Classic HID and Bluetooth LE HID devices connect through the application processor's radio; discovery, pairing, reconnection and removal are managed by the application processor and started from the UI; pairings are persisted and paired devices reconnect without user action; the stack is BlueZ with the Linux kernel HID drivers; the hub is discoverable and accepts new pairings only during a pairing window started from the UI, and then accepts whatever pairing method the device supports, including legacy pairing, and otherwise accepts connections only from paired devices (`SRS-IN-023`) | ICD-BT-001, SRS-V-018 |
| SAD-061 | F | Hub local interface: a native touchscreen UI on the application processor (`SAD-UI-001`), on the official Raspberry Pi Touch Display 2, 5-inch variant, connected to a CM4 MIPI DSI port; no browser-based interface and no desktop environment; the recovery input of the network controller is kept (`SAD-048`). The UI framework is proposed in `SAD-PRP-002`. Replaces `SAD-046` | SRS-V-010 |
| SAD-062 | F | UI role and independence: the touchscreen UI is required to set up and operate the hub (owner selection, player assignment, pairing, configuration), since without it the system is blind; automatic selection, once enabled from the UI, is the only selection made without a UI action. The UI runs in its own process outside the controller input path: once an owner is armed, a UI failure, restart or absence never interrupts controller input, and the UI is never a prerequisite for input already flowing (`SRS-UI-008`). Loss of the whole application processor is handled by `SAD-057` | SRS-V-016 |
| SAD-063 | F | Hub link: the application processor and the network controller communicate over a dedicated link with its own protocol, specified in a separate document, RPN-HLP (`SAD-LINK-010`), independent of RPN-PS and of its wire version: version negotiation, complete controller-state updates, device connection and disconnection notifications, configuration commands, network status and diagnostics, heartbeats with fault detection, sequence numbers and integrity checks, and the feedback and management traffic that existing requirements need (`SAD-LINK-001`). The application processor initiates a transfer promptly when new input arrives, without unnecessary periodic polling. SPI is the preferred initial physical layer (`SAD-PRP-003`) | ICD-LINK-001, SRS-V-017 |
| SAD-064 | F | Application-processor software: independent components (peripheral discovery and management, USB input, Bluetooth input, input normalisation and mapping, controller management service, hub-link service, touchscreen UI, configuration and persistent storage, diagnostics and logging) as lightweight Linux services; the controller-processing service is independent of the UI; latency-sensitive input processing runs at a scheduling priority above the UI and non-critical services; the hub link sits behind a software abstraction (`SAD-COMP-HUB`). The scheduling configuration is `SAD-073` | SRS-V-016, SRS-V-018 |
| SAD-065 | F | Peripheral extensibility: a new USB or Bluetooth peripheral that the established input model (`PS-DATA-INPUT`) can represent is supported by application-processor software alone, without changes to console adapters, the network controller or RPN-PS (`SRS-EXT-002`) | SRS-V-001 |
| SAD-066 | F | Latency evidence: USB and Bluetooth input latency, application-processor processing and hub-link transfer are measured experimentally, with median, 99th and 99.9th percentile and maximum, under system load (`SRS-PERF-007`, `SAD-PROTO-001..005`). The 1 ms hub-processing allocation of `SRS-PERF-004` is a target to be confirmed by those measurements | SRS-V-007, SRS-V-018 |
| SAD-067 | F | Bluetooth timing: Bluetooth input devices are accepted with relaxed timing. The end-to-end latency bound (`SRS-PERF-004`) and the device-loss detection bound (`SRS-IN-013`) apply to USB devices; for Bluetooth devices the corresponding values are measured and reported, not bounded (`SRS-IN-024`). Everything from the network controller onwards (`SRS-PERF-001`, `SRS-PERF-005`, the lease, neutralisation and ownership safety) applies to every device whatever its transport | SRS-V-007, SRS-V-018 |
| SAD-068 | F | Hub allocation: the network controller runs the `SAD-OWN-001` transition engine (ROUTES, ROUTES_AMEND, ARM, REVOKE), renews and guards the lease, validates intent against adapter CAPS, runs automatic selection, keeps the roster and the automatic-selection setting in its configuration store, and is authoritative for the live network state (owner, armed state, generation, installed routes). The application processor holds the intent (selected console, player assignment, mapping choices, lossy approvals, source masks) and keeps player assignments, approvals, remappings, calibrations, controller profiles, Bluetooth pairings and UI and system settings on its eMMC. After a restart, the application processor reads the live network state over the link and adopts it, and changes it only by a new request. Adopted from `SAD-PRP-004`, `SAD-PRP-005` and `SAD-PRP-011` | SRS-V-016, SRS-V-017 |
| SAD-069 | F | Application-processor system: a trimmed Raspberry Pi OS Lite image (`SAD-055`) in two read-only system images (A/B), with automatic rollback to the previous image when a new one does not start correctly; persisted data on a separate writable partition written by atomic commits, so power may be removed at any instant without an orderly shutdown and no hold-up energy is fitted; software updates as SWUpdate packages checked by SHA-256, without signatures (the posture of `SAD-030`), delivered on the USB drive (`SAD-047`) and started from the UI; recovery by reprogramming the eMMC through the CM4's USB boot mode on its native USB port (`SAD-059`), selected without Linux by a host connected to that port when the hub is powered (`ICD-HUB-001`). From power-on, connected controllers reach the console within 20 s, measured to the start-up milestone of section 8; the eMMC layout, trial boot, commit and rollback follow section 8 | SRS-V-012, SRS-V-016 |
| SAD-070 | F | Network-controller update: the application processor reads the image file from the USB drive and sends it over the hub link; the link protocol carries the transfer with the staging, verification, trial-boot and rollback rules of `SAD-030` and `PS-SVC-UPDATE`, and activation requires the hub's recovery button, the network controller's physical update enable, sampled and enforced by the network controller itself. The update runs in network-controller maintenance (no owner armed, no arming, automatic selection suspended); before resetting into the new image the network controller durably records the activation, and the application processor learns the outcome only from the network controller's durable image state after the reset, never from its reset cause, and never re-activates automatically (RPN-HLP NC_UPDATE, NC_MAINTENANCE, READ_NC_UPDATE_STATE). Recovery over SWD is kept (`SAD-048`) | SRS-V-012 |
| SAD-071 | F | Hub time: a battery-backed real-time clock, read by the application processor, time-stamps logs and diagnostic snapshots and is set from the UI; USB-drive file names stay independent of it (`SAD-PERSIST-001`); the RPN Core uses no wall-clock time | ICD-HUB-001 |
| SAD-072 | F | Hub indication: the touchscreen is the hub's only indicator and the network controller's recovery button its only physical control; there are no status LEDs. While the application processor or the touchscreen is unavailable the hub gives no local indication; the network controller keeps its diagnostics for the application processor to read when it returns. This is a documented limitation of the local indication of `SRS-NET-007` for the hub | SRS-V-010 |
| SAD-073 | F | Input-path scheduling: a standard Raspberry Pi OS kernel; the USB and Bluetooth input services, the controller management service and the hub-link service run at real-time (SCHED_FIFO) priorities above the UI and every other service. A PREEMPT_RT kernel, CPU isolation or interrupt-thread tuning is adopted only if the measurements `SAD-PROTO-001..003` show that the standard kernel misses `SRS-PERF-004` | SRS-V-007, SRS-V-018 |
| SAD-074 | F | Hub-link liveness: every valid message counts as a heartbeat; an endpoint that has sent nothing for 10 ms sends a heartbeat; an endpoint that receives no valid message for 50 ms declares its peer lost (`RPN-HLP` section 6) | SRS-V-016, SRS-V-017 |
| SAD-075 | F | Hub-link physical layer: SPI with the application processor as master and the network controller's hardware PL022 as slave, in SPI mode 3 (CPOL 1, CPHA 1) so chip select stays asserted for a whole transfer, 8 MHz, DMA; a level DATA_READY from the network controller; NC_RESET asserted by the application processor only on an explicit UI request, and only when a reply from the network controller in the current link session, read after that request, reports that no owner is armed; never automatically, so a lost network controller recovers through its own watchdog, and otherwise the UI asks the user to power-cycle the hub (project owner, 2026-12-18); the UART carries the network controller's debug log. Adopted from `SAD-PRP-003` | ICD-LINK-001, ICD-VER-032 |
| SAD-076 | F | Hub mechanics: the application processor is cooled by a fan; the CM4 service USB port is reachable from outside the enclosure; the Wi-Fi/Bluetooth antenna is external. The mechanical baseline is proposed in `SAD-PRP-012` and refined in the mechanical design (`SAD-OPEN-021`) | ICD-HUB-001 |
| SAD-077 | F | Hub-link allocation: in normal gameplay (no link errors and no management transfer active) a controller state reaches the network controller within 0.3 ms of being complete at the application processor; while a management transfer runs (firmware, configuration or accessory transfers, which are maintenance operations, including a live accessory export while an owner is armed), or while a READ_NETWORK_STATE is outstanding (including those issued automatically after a sequence gap or roster change), the allocation is relaxed to 0.6 ms until it completes (RPN-HLP section 8). The time is measured for every entry from its completed sample; gap and transfer overheads beyond the RPN-HLP budget reduce the content admitted in the normal profile, not the allocations. The end-to-end bound of `SRS-PERF-004` is unchanged | SRS-V-007, SRS-V-017 |
| SAD-078 | F | Per-player source freshness, separate from link liveness (REVIEW-002 RR-002-01): while a player's device is healthy the application processor sends that player's complete state at least every 10 ms, also when unchanged, and only on evidence from the device's input producer (a report or a positive health confirmation), never by repeating an earlier state; the network controller makes that player alone neutral after 50 ms without a state carrying the player's current binding. A state with a binding the network controller does not hold makes the player neutral until the binding is announced and validated, so a lost disconnection fails neutral. Link loss or an application-processor restart neutralises every player (`SAD-057`); a stale source, a lost device or a binding mismatch neutralises only that player. Reuses the 10 ms and 50 ms timers of `SAD-074` (RPN-HLP HLP-STS-004) | SRS-V-016, SRS-V-017 |
| SAD-079 | F | Application-processor loss during an ownership transition (REVIEW-002 RR-002-03): the loss is linearised at its detection by the network controller. From then on the network controller starts no new transition step and suspends automatic selection. An intent accepted but not yet on the bus is abandoned, and the current owner, if any, stays armed with neutral input. A REVOKE already sent, acknowledged or not, is completed (acknowledgement and drain, or the 110 ms guard), with no owner armed afterwards and the new owner not armed. An ARM with an uncertain outcome is resolved by its exact retry or a STATUS read under the PS retry rules: an adapter confirmed armed with that generation is the current owner and stays armed with neutral input; otherwise its renewals stop and its lease expires. A route change applied to some adapters but not confirmed for others keeps each confirmed generation and resolves each uncertain one the same way before any live input. When the application processor returns, the network controller accepts no live state or new intent until every uncertain outcome is resolved, and reports the outcome, including abandoned intent, in its network state (RPN-HLP READ_NETWORK_STATE); the application processor adopts it and never re-issues lost intent automatically. The result may be no owner armed, which is safe; the user then selects again | SRS-V-016, RPN-HLP HLP-V-002 |
| SAD-080 | F | Management-operation lifecycle (REVIEW-002 RR-002-09): the network controller admits a management operation on an adapter once, when it opens, and keeps its phase (OPEN, STAGING, live READ, WORKING, CLOSE) and token. An owner change involving the target adapter (manual or automatic) or a loss of the application processor aborts an operation in STAGING or live READ; an operation in WORKING runs to completion and is polled. The network controller closes the token and leaves adapter maintenance by itself, keeps the outcome for the application processor and the UI, and continues operations on other adapters. Automatic selection takes precedence over management operations that are not WORKING and is never delayed by an export, so an export from an adapter that gains or loses ownership is aborted and can be retried by the user (RPN-HLP section 7.8) | SRS-V-015, RPN-HLP HLP-V-005 |

Withdrawn register entries keep their rows so that references resolve; their identifiers
are listed in [SRS section 1](SRS.md#1-purpose-and-interpretation) and never reused.

### Proposed implementations

These are preferred implementations, not decisions. Each is confirmed, changed or
replaced after the prototyping and validation of section 12; confirmation moves it into
the register above.

| ID | Proposal | Confirmed by |
|---|---|---|
| SAD-PRP-001 | Adopted by the project owner on 2026-12-11 as part of `SAD-061` (5-inch variant) | - |
| SAD-PRP-002 | UI framework: LVGL as the initial framework, rendering directly through the Linux display interface (DRM/KMS or framebuffer) and reading touch through the Linux input interface, without a display server or desktop session | UI prototype; `SAD-PROTO-006` (UI faults do not reach the input path) |
| SAD-PRP-003 | Adopted by the project owner on 2026-12-16 as `SAD-075` | - |
| SAD-PRP-004 | Adopted by the project owner on 2026-12-11 as part of `SAD-068` | - |
| SAD-PRP-005 | Adopted by the project owner on 2026-12-11 as part of `SAD-068` | - |
| SAD-PRP-006 | Network controller firmware reuses the RPN-AFS transport, codec, platform abstraction, configuration store, diagnostics and update modules; the bus-master scheduler, ownership engine, management client and hub-link endpoint are hub-specific modules | Design review; host simulation (`AFS-005`) |
| SAD-PRP-007 | Adopted by the project owner on 2026-12-17 (RPN-HLP section 7.2) | - |
| SAD-PRP-008 | Network controller part: RP2350A, preferably the RP2354A with 2 MB stacked flash (`SAD-018`), with the provisional resource table of `ICD-HUB-001`, its SRAM map and its flash map (boot stage, image slots A and B, configuration and runtime storage), all within the 70 % rule except the named indivisible instances of `SAD-026`. The part variant is frozen only after the pin multiplexing, the interrupt and DMA schedule and a worst-case load measurement; if flash or SRAM cannot meet the rule, a larger RP2350-family variant or external flash is chosen | Network controller prototype |
| SAD-PRP-009 | Adopted by the project owner on 2026-12-17 (RPN-HLP section 4) | - |
| SAD-PRP-010 | Adopted by the project owner on 2026-12-11 as part of `SAD-057` | - |
| SAD-PRP-011 | Adopted by the project owner on 2026-12-11 as part of `SAD-068` | - |
| SAD-PRP-012 | Hub mechanical baseline (engineering judgement, project owner 2026-12-17; refined in the mechanical design). Enclosure: desktop unit in plastic (ABS or PC/ABS), so the radio is not shielded; a chassis-ground point on the hub board, joined to the hub logic ground at the supply input, is the "hub enclosure ground" to which the bus cable shield is bonded (`ICD-NET-002`). Front: the 5-inch Touch Display 2 in landscape orientation (the native-portrait panel rotated by the UI to 1280 x 720), fixed from behind on its M2.5 mounting points behind a bezel and tilted back about 15 degrees; two of the four USB-A host ports. Rear: the 12 V barrel jack, the RJ45 bus receptacle with its label, the other two USB-A host ports, an RP-SMA antenna connector with an external dipole, the CM4 service port as a USB-C receptacle, and the recovery button recessed so it needs a tool. Antenna: the CM4's u.FL connector to the rear RP-SMA through a cable of at most 200 mm, as in the CM4 antenna kit, routed away from the fan and the 5 V converter. Cooling: a 30 mm, 5 V fan with tachometer and PWM drawing air from vents at the bottom front past the CM4 heatsink and out at the rear; the application processor drives it from its CPU temperature (off below 55 degC, rising linearly to full speed at 70 degC) and shows a fan fault on the UI; a fan failure never affects the RPN Core, and the CM4's own thermal throttling remains the last protection | Mechanical design; `SAD-PROTO-007` (thermal and power) |

Dependency chain: console and peripheral coverage -> timing and resource budget -> MCU
and storage choice -> power and isolation -> harness. Independently, USB and Bluetooth
device classes -> application-processor host topology and radio -> hub power budget; and
measured input latency -> Linux scheduling configuration and hub-link clock and protocol.
The bus cadence and lease depend on measured clock and turnaround bounds, not the reverse.

## 4. Components and data flow

### SAD-COMP-HUB

The hub has two processing components joined by the hub link (section 1.1). Ownership
and routing are allocated by `SAD-068`.

```text
APPLICATION PROCESSOR (CM4, Linux)                          [Controller Hub subsystem]

 USB host ------> USB input subsystem ---------+
 Bluetooth -----> Bluetooth input subsystem ---+--> peripheral discovery and management
                                               |      (pairing, connection, identity)
                                               v
                  input normalisation and mapping (calibration, remapping, profiles,
                                               |   device-specific handlers)
                                               v
 touchscreen UI <---- IPC ----> controller management service (player contexts [0..3],
 (own process)                  player assignment, ownership and routing intent,
                                device status, feedback output to HID devices)
                                               |
 configuration and persistent storage (eMMC)   v
 diagnostics and logging          hub-link service (link protocol behind an abstraction)
 USB-drive files                               |
=============================== hub link (SPI + data-ready) ===== subsystem boundary ====
NETWORK CONTROLLER (RP2350)                    |                      [RPN Core subsystem]
                                               v
            link endpoint -> latest complete state per player [0..3]
                                               |
            ownership and route execution (SAD-OWN-001), lease and guards
                                               |
            snapshot scheduler / bus master ------> addressed adapter
            management client: discovery, commissioning, CAPS, STATUS, services
            feedback relay <- FEEDBACK_POLL;  configuration store;  diagnostics
```

Application-processor components (`SAD-064`):

| Component | Responsibility and forbidden coupling |
|---|---|
| Peripheral discovery and management | Discover, pair, connect, reconnect and remove USB and Bluetooth devices; persist pairings; identify a device by VID, PID and serial number where it has one (`SRS-UI-005`); report connection changes to the controller management service; mount a USB flash drive (`SAD-047`); no console packet encoding |
| USB input subsystem | Receive HID reports from USB devices; parse descriptors under the subset of `SAD-MAP-001`; detect connection changes, including repeated transfer errors on a device's own endpoint |
| Bluetooth input subsystem | Receive HID reports from Bluetooth Classic and BLE devices; same descriptor rules; detect link loss; relaxed timing (`SAD-067`) |
| Input normalisation and mapping | Device-to-generic positions, axes, pressure, pointer counters and key usages; device-specific handlers where generic HID is insufficient (`SAD-022`); apply the device's calibration and remapping (`SAD-029`); no console button labels |
| Controller management service | Bind one physical device per player; keep the player contexts, capabilities and most recent state; on device removal keep the context and supply a neutral state (`SAD-010`); hold ownership and routing intent (`SAD-068`); route feedback to the bound device; independent of the UI (`SAD-062`) |
| Hub-link service | The only component that talks to the network controller; implements the link protocol of `SAD-LINK-001` behind a software abstraction, so the physical layer can change without changing its users |
| Touchscreen UI | `SAD-UI-001`; a client of the controller management service; never on the input path and never silently arms |
| Configuration and persistent storage | The application processor's persisted data (`SAD-068`), committed atomically on the writable partition so a power loss leaves the previous valid copy (`SRS-CFG-001`, `SAD-069`) |
| Diagnostics and logging | Hub-side counters and logs, the network diagnostics received over the link, and diagnostic snapshots for the USB drive |

Network-controller components (`SAD-056`):

| Component | Responsibility and forbidden coupling |
|---|---|
| Link endpoint | Receive complete controller states and commands; send status, diagnostics, feedback and management replies; detect heartbeat loss (`SAD-057`); never delays a bus slot |
| Ownership and route execution | Execute owner selection and safe transitions (`SAD-OWN-001`) from the intent received over the link (automatic selection runs here, `SAD-068`); configure a route for every emulated port (`SAD-033`); validate player/port uniqueness and advertised compatibility; accept a replacement device in place only if it supplies every control in the route's source masks, otherwise amend the route |
| Bus master | Encode PS frames, one outstanding exchange, session/transaction lifecycle, scheduling and retries (`SAD-SCHED-001`) |
| Management client | Read capabilities, status and diagnostics; set user options; enumerate and commission nodes; move storage, configuration and update data between the application processor and adapters in permitted states |
| Configuration store and diagnostics | As for every RPN Core node (`SAD-027`, `PS-SVC-DIAGNOSTICS`) |

A device requiring controls outside `PS-DATA-INPUT` is presented through the controls
it has; a control without a generic position is not transmitted and the device's
capability descriptor shows that.

### SAD-COMP-ADAPTER

```text
UART/RS-485 -> bounded framing -> transaction/session dispatcher
                                      |
          +---------------------------+-------------------------+
          |                           |                         |
  ownership/routes/input       management services       feedback queue
          |                           |                         ^
  mapping + double buffer     configuration/storage             |
          |                           |                         |
  console timing driver <---- local accessory backend ----------+
          |
       console                 display driver (local)
```

| Component | Responsibility |
|---|---|
| Network transport | DMA ring buffers, COBS/CRC, bounded frame parsing, driver direction, enumeration presence signal |
| Dispatcher | Session/version validation, duplicate rules and fixed service dispatch |
| Input endpoint | Validate the complete route generation and snapshot; convert and atomically publish all routed ports; present the idle identity with neutral controls on ports without an active device (`SAD-011`) |
| Console driver | Console electrical/protocol timing, virtual device identity, mode transitions, safe neutral behaviour, activity evidence (`SAD-028`) |
| Storage backend | FRAM banks, snapshot region, bank-select record, export locking |
| Feedback endpoint | Translate console feedback (rumble, force, keyboard LEDs) into generic queued effects with port/player/generation |
| Display driver | `SAD-DISP-001`; runs at the lowest priority and never delays a console transaction |
| Configuration store | Address record, configuration, user options and accessory identities with mirrored CRC-protected records; the address is written after the ASSIGN reply and never inside a response window |
| Platform HAL | Time, watchdog, UART, GPIO/PIO/DMA, I2C, SPI, flash and reset; explicit capabilities, not imaginary uniform hardware |
| Diagnostics | Bounded counters, last fault and resource high-water marks |

### SAD-ADAPT-001: multi-processor adapters

One adapter is one bus node (`SRS-SYS-006`) even when it contains several processors. A
single **gateway processor** owns the RS-485 node, the UID, the address, the session,
the lease and the neutralisation decision. Other processors (one per Original Xbox USB
device port, because each RP2350 has one USB controller) are reached over an internal
link owned by the gateway (Annex J).

- The gateway validates and maps INPUT as a set, then forwards each port's validated
  record over the internal link; no processor other than the gateway accepts bus
  traffic. Each processor installs its port's record atomically; a forwarding failure
  neutralises that port and raises fault 2; the annex bounds the skew (`SAD-050`).
- The gateway enforces the lease. Every other processor also applies a local deadline:
  the gateway sends a refresh every 0.2 ms while armed, and a processor that receives no
  valid refresh for 0.5 ms neutralises its port by itself, so link failure cannot leave
  live controls beyond the annex's bound. The gateway acknowledges REVOKE only after
  every processor has confirmed neutral where that fits the response deadline (Annex J),
  and each forwarded record is confirmed within the forwarding deadline that the annex
  establishes by measurement, otherwise the gateway treats it as a forwarding failure.
  The gateway's bus response to INPUT confirms installation at the gateway only
  (`SAD-050`).
- Inhibit, REVOKE and expiry reach the other processors as an explicit neutral command
  and as the absence of refresh; the annex's `neutralisation_bound_us` covers the whole
  path.
- Update images for each processor role are staged by the gateway and forwarded over
  the internal link (`SAD-PERSIST-001`).

### SAD-MAP-001: mappings, capability ownership and accepted HID devices

The hub stores physical source capabilities separately from adapter descriptors. The
adapter advertises ports, virtual peripheral IDs, record kinds, supported and required
controls, feedback functions, user options and validated simultaneous combinations. The
hub transmits the route's source masks in ROUTES. The adapter validates compatibility;
both UI and adapter reject unapproved lossy mappings. A replacement device is accepted
in place only if it supplies every control in the route's source masks (the hub sends
only controls inside them), so the adapter's validation and the user's approvals still
hold; otherwise its record stays neutral until the route is amended (`SAD-010`,
`SAD-033`).

Device normalisation uses physical face positions (south/east/west/north), shoulders,
digital triggers, stick clicks, directional buttons, menu and auxiliary functions,
shift buttons, sticks, analog triggers, steering and pedals. `PS-DATA-INPUT` owns exact
units, bit assignments and neutral values. Mapping thresholds, dead zones and hysteresis
are versioned adapter mapping data; opposing directional inputs resolve to neutral per
axis.

**Accepted HID subset** (`SRS-IN-012`). The hub accepts a device when its report
descriptor parses under these rules:

- Top-level application collections from the Generic Desktop page: Game Pad, Joystick,
  Mouse or Keyboard; or from the Simulation Controls page: Automobile Simulation Device.
- Inputs: Button page, up to 32 buttons; Generic Desktop X, Y, Z, Rx, Ry, Rz, Slider,
  Dial and Wheel with 8- or 16-bit fields, signed or unsigned, within their logical
  limits; hat switch with four or eight positions plus null; Simulation Controls
  Steering, Accelerator and Brake (Clutch fields are parsed and ignored); Keyboard page
  modifiers (E0h to E7h) and a key array; constant and padding fields; report IDs.
- Outputs: LED page (Num Lock, Caps Lock, Scroll Lock, Compose, Kana); Haptics
  page simple haptic controller (intensity of its waveforms); Physical Interface Device
  page constant force, spring and damper effects with Set Effect, Set Constant Force,
  Set Condition and Effect Operation reports.
- Boot-protocol mice and keyboards are accepted through the same rules.

**Transports.** The same rules apply to a report descriptor delivered over USB, over
Bluetooth Classic HID or over Bluetooth LE HID over GATT; the generic model does not
depend on the transport. Feedback output uses the same output pages on each transport.

**Device-specific handlers** (`SAD-022`). Where a device does not expose usable
input through this subset (for example it needs a vendor initialisation, uses vendor
reports, or exposes feedback only through vendor output reports), a handler on the
application processor may translate it into the same generic positions, record kinds
and feedback paths, and the device's capability descriptor states what the handler
supplies. A handler never changes `PS-DATA-INPUT`, an adapter or the network
controller (`SAD-065`). The handlers are the HID drivers of the Linux kernel in the
application-processor image; the project writes none of its own (`SAD-022`), and the
kernel's licence is recorded under `SRS-LIC-001`.

**Acceptance corpus** (`SRS-V-002`). The project owns a corpus of reference report
descriptors and report streams, each with its expected parse: gamepad with 16 buttons,
four 8-bit axes and a hat; fight stick with 12 buttons and a hat; hat-only digital pad;
gamepad with 16-bit axes and report IDs; gamepad with two analog triggers; wheel with
16-bit steering, separate pedals and shift paddles; wheel with Physical Interface Device
force feedback; gamepad with a Haptics output; boot-protocol mouse with wheel; keyboard
with LED output; and negative cases (a vendor-class device, a descriptor exceeding the
subset, a malformed descriptor). The corpus is exercised over USB.

**Bluetooth acceptance corpus** (`SRS-V-002`, `SRS-V-018`). The Bluetooth corpus mirrors
the USB device classes where Bluetooth devices of that class are common. Each entry is a
reference device with its recorded descriptor and report streams; the named products are
examples of the class, replaceable by an equivalent device:

| Entry | Transport | Class and path | Example |
|---|---|---|---|
| BT-1 | Classic | Gamepad accepted by descriptor parsing, hat and analog sticks | 8BitDo SN30 Pro in its generic Bluetooth HID mode |
| BT-2 | Classic | Gamepad handled by a Linux kernel HID driver, with rumble | Sony DualShock 4 or DualSense |
| BT-3 | Classic | Gamepad handled by a Linux kernel HID driver, with digital triggers | Nintendo Switch Pro Controller |
| BT-4 | LE | Gamepad over HID over GATT, with rumble | Xbox Wireless Controller with Bluetooth LE firmware |
| BT-5 | Classic | Fight stick | 8BitDo Arcade Stick in Bluetooth mode |
| BT-6 | Classic | Keyboard with LED output | Any Bluetooth Classic HID keyboard with lock LEDs |
| BT-7 | LE | Keyboard | Any Bluetooth LE HID keyboard |
| BT-8 | LE | Mouse with wheel | Any Bluetooth LE HID mouse |
| BT-N1 | Classic | Negative: a device outside the HID subset and without a kernel driver is refused | Any such device |
| BT-N2 | Both | Negative: a pairing attempt outside the UI pairing window is refused (`SAD-060`) | Any corpus device |

Racing wheels are not in the Bluetooth corpus. A wheel class that has not been tested
on a transport is **unqualified** on that transport, not unsupported: a Bluetooth wheel
whose descriptor parses is accepted under `SRS-IN-018` without corpus coverage or a
qualification claim. A force-feedback wheel needs its own supply (`ICD-PWR-001`).

**Corpus fixtures and inventory** (`SRS-V-002`, `SRS-V-018`). Every corpus entry, USB and
Bluetooth, is held as checked-in fixtures: the report descriptor, recorded report
streams and, for a device handled by a kernel driver, the driver that binds it. The
application-processor image is accompanied by an inventory of the kernel version and
configuration, the HID drivers enabled, BlueZ and the firmware version of each reference
device used for qualification. The corpus includes the negative devices (USB negative
descriptors, BT-N1, BT-N2).

**Output capability by transport.** Which feedback outputs a reference device delivers is
recorded per transport, since a kernel driver may expose an output on USB and not on
Bluetooth or the reverse:

| Output | USB path | Bluetooth path |
|---|---|---|
| Rumble | Haptics page or PID periodic effect; kernel force-feedback interface of a device driver | As USB where the driver supports it over Bluetooth (BT-2, BT-4 are the reference cases) |
| Constant force, spring, damper | PID effects | Unqualified (no Bluetooth wheel in the corpus) |
| Keyboard lock LEDs | LED page output report | LED output report (BT-6) |

The qualification records, per corpus entry and transport, which outputs were observed;
an output not observed is reported as not delivered, never assumed.

An adapter mapping declares, for example, whether a fight stick direction drives a
digital pad, whether stick input may substitute for a pad, and whether triggers map to
digital buttons. The route selects mapping, not identity, so arming does not change
what the console sees (`SRS-IN-011`).

### SAD-MAP-002: controller-coverage matrix

Generic positions are those of `PS-DATA-INPUT`. Console elements come from the annexes.
"Lossy" means a console element with no direct generic source in a typical device; the
mapping then uses an explicit, user-approved normalisation (`SRS-IN-006/007`).

| Console / peripheral | Console elements | Record kind and generic coverage | Lossy elements |
|---|---|---|---|
| NES standard pad, NES Max | D-pad, A, B, Select, Start; turbo A/B | Pad: face, menu | None (turbo is adapter behaviour) |
| SNES standard pad | D-pad, A, B, X, Y, L, R, Select, Start | Pad: complete | None |
| SNES Mouse | Two buttons, X/Y motion | Pointer | None |
| Mega Drive 3-button / 6-button | D-pad, A, B, C, Start; X, Y, Z, Mode | Pad: four face, shoulders, digital triggers, menu | None with digital L2/R2 |
| Mega Mouse | Four buttons, X/Y motion | Pointer | None |
| Saturn digital pad, Virtua Stick, Twin Stick | D-pad, A, B, C, X, Y, Z, L, R, Start (Twin Stick: two sticks on the pad bits) | Pad: four face, shoulders, digital triggers, menu | Twin Stick: right stick directions from face buttons |
| Saturn 3D Control Pad | Pad elements, analog stick, analog L/R | Pad: left stick, triggers 4/5 | None |
| Saturn Keyboard, Shuttle Mouse | Keys and locks; pointer | Keyboard; pointer | None |
| Saturn Arcade Racer | Steering, buttons | Pad: steering, face | None with a wheel; stick X from a pad |
| N64 standard controller | D-pad, A, B, Z, L, R, Start, four C buttons, stick | Pad: face, shoulders, left stick, right stick for C | Z and C buttons need explicit mapping |
| N64 fishing controller, steering wheel | Standard controller identity, reel / steering | Pad: stick axes, steering | Reel from an axis |
| GameCube standard controller | D-pad, A, B, X, Y, Z, Start, analog L/R plus click, main and C stick | Pad: face, sticks, triggers 4/5 | Z and the L/R click need mapping |
| GameCube keyboard, steering wheel | Keys; steering, pedals | Keyboard; pad with steering and pedals | None |
| Dreamcast controller, Arcade Stick | D-pad, A, B, X, Y, Start, stick, analog L/R | Pad: face, left stick, triggers 4/5 | None |
| Dreamcast Race Controller | Steering, pedals, buttons | Pad: steering, pedals 4/5 | None with a wheel |
| Dreamcast Fishing Controller | Reel, rod motion, buttons | Pad: axes | Motion axes from generic axes |
| Dreamcast Keyboard, Mouse | Keys; pointer | Keyboard; pointer | None |
| PlayStation digital / DualShock | D-pad, cross, circle, square, triangle, L1, R1, L2, R2, Select, Start; sticks, L3/R3 | Pad: face, shoulders, digital triggers, sticks, stick clicks, menu | None |
| NeGcon, PlayStation wheel | Twist, analog I, II, L; buttons | Pad: steering (twist), triggers and pedals | Twist from a stick without a wheel |
| Jogcon | Dial, buttons, motor | Pad: steering axis for the dial | Dial from a stick without a wheel |
| PlayStation Mouse | Two buttons, motion | Pointer | None |
| PlayStation 2 DualShock 2 | As DualShock, plus pressure on twelve buttons | Pad with pressure | Pressure from a binary source |
| PlayStation 2 wheel | Steering, pedals | Pad: steering, pedals | None with a wheel |
| Original Xbox controller, Arcade Stick | D-pad, A, B, X, Y, Black, White (analog), Start, Back, L3/R3, sticks, analog L/R | Pad with pressure: face and shoulder pressure, sticks, triggers 4/5 | Pressure from a binary source |
| Original Xbox Steering Wheel | Steering, pedals, buttons | Pad: steering, pedals | None with a wheel |
| Fight stick (eight-button HID source) | Four face, L1/R1, L2/R2 | Four face, shoulders, digital triggers | None |

### SAD-MAP-003: pointers, keyboards, wheels and pressure

- **Pointers.** The hub keeps per-device 16-bit wrapping counters of X, Y and wheel
  motion and sends them in every record; the adapter takes differences modulo 2^16 from
  the last installed record and converts them to the console mouse's format (sign and
  magnitude, overflow flags, 10-bit offset). The first valid record after an invalid one
  sets the reference and produces no motion. A lost INPUT therefore delays motion by one
  cadence and loses none.
- **Keyboards.** The hub sends the modifier byte and up to six pressed keys as HID
  keyboard usages in ascending order; more than six pressed keys report the HID
  roll-over error usage in every slot. The adapter converts usages to the console
  keyboard's codes and make/break events. Console lock-LED requests return as feedback
  kind 5 and drive the keyboard's LED output report.
- **Wheels.** Steering is axis 6; separate pedals use axes 4 (brake) and 5
  (accelerator) under a wheel mapping, and a combined pedal axis 7 serves consoles with
  one pedal axis; shift paddles and sequential shifters drive the shift-up and
  shift-down buttons, and an H-pattern shifter's gears are remapped to buttons by the
  user (`SAD-029`). A clutch is parsed and not transmitted.
- **Representation limits.** The generic model is lossy in known ways, shown to the user
  where relevant: a keyboard carries at most six non-modifier keys (more report the
  roll-over error); a console with one combined pedal axis receives two simultaneously
  pressed pedals as their difference on axis 7, so pressing both cannot be represented;
  a clutch is not transmitted; feedback reaches only the outputs the bound device and
  transport deliver (`SAD-MAP-001`).
- **Pressure.** Pressure index n follows the generic buttons listed in
  `PS-DATA-INPUT`; any device axis may be remapped to a pressure position (for example
  analog triggers to L2/R2 pressure).

### SAD-UI-001: hub user interface

The hub's user interface is a native touchscreen application on the application
processor on the 5-inch Raspberry Pi Touch Display 2 (`SAD-061`), proposed with LVGL
(`SAD-PRP-002`). It is a client of the controller management service and
runs in its own process: it reads state and sends requests, never sits on the input
path, and its failure, restart or absence never interrupts controller operation
(`SAD-062`). Every action that would arm or change live input asks for confirmation.
The interface provides these screens:

| Screen | Content and actions |
|---|---|
| Status (home) | Owner, armed/neutral state, players with their devices and routes in generic terms, activity of every adapter (active, inactive, unknown, offline), application-processor and hub-link health, persistent faults |
| Select console | Roster adapters with readiness; manual selection; automatic selection on or off (`SRS-OWN-007`) |
| Players | Assignment of the four players to the selected console's ports; device binding |
| Controllers | Connected and known USB and Bluetooth devices, their identity, battery and connection state where the device reports them, and their profiles; forget a device |
| Bluetooth | Discovery, pairing and removal of Bluetooth Classic and BLE devices (`SRS-IN-023`) |
| Mapping | Mapping ID per route; lossy-approval requests (`SRS-UI-005`); remapping editor: the hub steps through the generic positions the mapping uses, sends a PROMPT so the adapter display shows the console name, and records the device control the user presses (`SRS-IN-021`) |
| Calibrate | Per-device routine: centre, then full travel of every axis, then dead zone (`SRS-IN-022`) |
| Adapter options | User options of the selected adapter with PROMPT names on its display (`SRS-UI-007`) |
| Adapters | Roster, add adapter (`SRS-NET-012`), discover unknown adapters (`SRS-NET-011`), remove a member; available while no owner is armed |
| Network | Network monitoring and diagnostics: node states, STATUS and DIAGNOSTICS counters, bus and hub-link error counters, the network controller's last fault |
| USB drive | Export and import accessory images, export and import configurations, update adapters and the hub, export a diagnostic snapshot (`SAD-047`) |
| System | System configuration: display and Bluetooth settings, date and time (`SAD-071`), software versions of both hub processors, restart of the UI or the hub |

While the UI starts, the touchscreen shows the project logo (`docs/assets`), in the
variant matching the UI background. The hub display shows hub information in generic terms; where an adapter supplies the
console-specific names of controls and options, the touchscreen may show them as well,
and the adapter display keeps showing them (`SAD-045`, through PS CAPS kind 6). Navigation, layout and the visual design are not
specified here.

### SAD-DISP-001: adapter display

The adapter display (`ICD-CAP-021`) shows, in the console's own terms: the node state and
fault; for each port its peripheral, its accessory and the player routed to it; the
mapping of the selected route with console button names; the user options; the item of a
PROMPT received from the hub; and on the Dreamcast adapter the VMU screen of each port,
in a 2 x 2 grid of 48 x 32 images, refreshed at up to 10 frames per second from the
console's VMU display writes. Display data never crosses the bus. The display driver runs
at the lowest priority and its I2C transfers are scheduled between console transactions.

## 5. SAD-OWN-001: ownership and routing

**Allocation in the hub.** The policy below is unchanged by the Controller Hub. Its
transition engine, the hub states, the guards and the lease renewals run on the network
controller (`SAD-056`); the application processor supplies the selection request, player
assignment, mapping choices, approvals and source masks over the hub link
(`SAD-068`). In this section "hub reboot" means a reset of the network controller,
which passes through BOOT_GUARD; a restart of the application processor alone does not
end the bus session and is handled by `SAD-057`; a transition in progress when the
application processor is lost is resolved by `SAD-079`.

### Policy

Default selection mode is **manual**. At boot there is no owner. Manual selection may
choose a ready adapter even if activity is unknown; the UI shows the uncertainty. A
definite unsafe or unready electrical or peripheral state cannot be overridden by
selection.

Opt-in automatic mode selects a candidate only if exactly one ready adapter reports
stable `ACTIVE` for 500 ms, every other enrolled adapter is `INACTIVE` (an enrolled
adapter that does not answer counts as INACTIVE, since it is unpowered, `SAD-028`), and
every answering roster node has a current status no older than 500 ms. `UNKNOWN`, stale
status of an answering node or multiple active nodes block automatic selection. No
automatic takeover occurs while an owner exists. For an owner selected automatically,
inactivity stable for 2 s initiates release, and unknown or stale status initiates
release after 500 ms without fresh evidence; an owner selected manually stays until the
user releases it or a fault, lease expiry or bus failure ends the ownership. Bus failure independently triggers the adapter lease
timeout. These activity periods are distinct from the 100 ms safety lease. Manual and
automatic paths use exactly the same transition engine.

### Hub states

| State | Entry/action | Exit |
|---|---|---|
| BOOT_GUARD | Stop transmitting old traffic; create new non-repeating session; inhibit local routes/effects; wait 110 ms | Scan roster and negotiate, then NO_OWNER |
| NO_OWNER | No live input grants; neutral state; accept selection request; USB-drive maintenance allowed | Valid target -> PREPARE |
| PREPARE | Confirm descriptors/version; configure a route for every emulated port while the target is inhibited; obtain new generation | Validation success -> ARMING; error -> NO_OWNER |
| ARMING | Send ARM with the complete generation; initially neutral | ACK then fresh snapshot -> ACTIVE; uncertainty -> RELEASING |
| ACTIVE | Periodic snapshots renew lease; poll feedback/status; records of ports without a device are neutral (`SAD-010`); route amendments (`SAD-033`) | Switch, peripheral change, timeout or release -> RELEASING |
| RELEASING | Stop all renewals; cancel queued old input; send REVOKE; stop physical effects | Inhibit ACK plus drain guard, or 110 ms since last possible renewal -> NO_OWNER or PREPARE queued target |
| FAULT | Inhibit, show explicit fault; no silent rearm | User recovery -> BOOT_GUARD |

**Route amendment while armed.** To bind a device to a port whose route cannot accept
it, to change a route's mapping, source controls or player, the hub sends
ROUTES_AMEND for that one port with a new generation. The adapter validates the amended
route against the complete set, installs neutral controls on that port before its
acknowledgement, adopts the new generation and keeps the other ports' installed records
live. The amendment does not renew the lease, and the adapter accepts INPUT only with
the new generation from then on, so the next INPUT both renews the lease and resumes the
amended port with a fresh record. A lost amendment acknowledgement is resolved by an
exact retry; if the outcome stays indeterminate, the hub releases (RELEASING). The
presented peripheral identity is never changed by an amendment (`SRS-IN-020`). A change
of peripheral uses release, configure and arm.

**Device removal and late join.** A physical device removal does not inhibit the
ownership generation: the hub keeps the player's route and sends its record neutral, so
the other players continue and the same INPUT keeps renewing the lease. A device bound
to a port, whether after a removal or for the first time, resumes in place when it
supplies every control in the route's source masks; otherwise the hub asks for any lossy
approval and amends the route.

`REVOKE` acknowledgement means neutral control state has been installed, pending input
discarded and effects stopped. A console transaction already in progress may finish
from its previously latched snapshot; console drivers bound that completion and declare
it as `neutralisation_bound_us` in CAPS (kind 4), proved by measurement at the console
connector (`ICD-VER-016`). The hub computes its guards from the maximum bound over
enrolled adapters (`SAD-008`).

The transfer engine starts a new ARM only after the old owner cannot still expose live
controls. After a revoke ACK it waits a further local drain guard, `max(2 ms, 2 x B)`
where `B` is the largest declared bound, before starting a new ARM; with all bounds at
most 1 ms this is 2 ms and exceeds the old console transaction's completion bound even
with both clocks at their worst drift. If a revoke ACK is lost, the hub waits the lease
guard rather than assume success. The 110 ms clock guard is measured from the latest
possible acceptance of the last old renewal (including any uncertain ARM), after queued
transmissions are cancelled: response completion, or the full per-opcode response
timeout when no reply arrived (`PS-TIMING`). The transport reports that timestamp. With
unknown old traffic on hub boot, a full guard precedes any new grant. A manual switch
completes within 500 ms nominal (`SRS-OWN-012`): the lost-revoke path costs the 110 ms
guard plus route configuration and ARM.

### Adapter states

```text
RESET -> UNASSIGNED            (no valid persisted address)
RESET -> INHIBITED             (valid persisted address; HELLO required before routes)
RESET -> RECOVERY              (recovery input asserted at power-up)
UNASSIGNED --address assignment--> INHIBITED or RECOVERY
INHIBITED --compatible HELLO + valid ROUTES--> CONFIGURED
CONFIGURED --ARM--> ARMED_NEUTRAL
ARMED_NEUTRAL --fresh complete INPUT--> LIVE
LIVE --fresh complete INPUT--> LIVE (renew lease)
ARMED_NEUTRAL / LIVE --ROUTES_AMEND--> same state, amended port neutral
ARMED_NEUTRAL / LIVE --REVOKE or expiry or fault--> INHIBITED
CONFIGURED --REVOKE, fault or route-invalidating OPTION--> INHIBITED
CONFIGURED --new ROUTES--> CONFIGURED
INHIBITED --exclusive maintenance admission--> MAINTENANCE
MAINTENANCE --safe close--> INHIBITED
MAINTENANCE --safe new-session takeover--> INHIBITED or RECOVERY
any --reset--> RESET
```

RECOVERY permits session negotiation and diagnostics, never ownership. UNASSIGNED is not
addressable by STATUS; the hub reaches it only through commissioning and enumeration.
The assigned address is persisted in the configuration store after the assignment reply,
so an ordinary adapter or console power cycle returns the node to INHIBITED at its
address and the hub confirms the UID in HELLO; no re-commissioning and no physical
commissioning enable are needed, consistent with `SRS-OWN-010`. Asserting the physical
commissioning enable clears the persisted address.

Generation is cleared when inhibition occurs; routes must be configured again. The
adapter enforces its own monotonic lease even if network parsing stops. Only accepted
ARM and newer complete INPUT renew it; amendments, status polls, duplicates, invalid
packets and unrelated commands do not. Session, route generation, port, player,
capabilities and sample sequences are checked before publishing.

Two independent time domains exist: hub session/transaction ordering and adapter local
lease time. No synchronised wall clock is required.

### Example: PlayStation 2 selected, two independent sources

The hub binds player 0 to a USB gamepad and player 1 to a fight stick. It selects one
PlayStation 2 adapter in multitap mode, receives its opaque compatible peripheral/mapping
IDs and configures player 0 -> port 0, player 1 -> port 1, player 2 -> port 2 and player
3 -> port 3; ports 2 and 3 have no device and carry neutral records. One INPUT publishes
all four records. If the fight stick is unplugged, player 1's record turns neutral while
player 0 plays on (`SAD-010`). When a third device is bound to player 2 and supplies the
route's required controls, it resumes in place; another powered adapter keeps answering
its console with neutral controls. Selecting it first releases the PlayStation 2 owner;
player contexts need not change, but routes and mapping compatibility are validated anew.

## 6. SAD-SCHED-001: concurrency and timing

The hub uses a monotonic deadline scheduler, not an unrestricted management request
queue. At each 1 ms boundary it selects the newest complete player samples and sends
the owner's INPUT, then one further exchange: FEEDBACK_POLL in even cycles, STATUS in
cycles 1 mod 4, and in cycles 3 mod 4 a management or live-export chunk when one is
pending, otherwise STATUS (`PS-TIMING`). Each opcode has its own response timeout, and a
non-input exchange is admitted only if its worst-case timeout path ends before the next
reserved input slot; the cycle budget shows that an INPUT and a STATUS or FEEDBACK_POLL
all timing out end at 0.77 ms. An INPUT is never retried: a lost exchange is replaced by
the next cycle's newest sample (`SRS-PERF-005`). A management chunk whose timeout path
does not fit is shrunk or moved to a later cycle. Without an owner the cycle carries no INPUT and
management chunks may follow one another.

Status scanning satisfies the automatic-policy freshness window for the enrolled roster
(31 nodes in 124 ms). Input and lease traffic always wins while armed.

The adapter separates a console real-time execution domain from network and management
work: console protocols run in PIO state machines with DMA on one core, network,
mapping and services on the other (`SAD-031`). Buffers and peripherals have one owner
each; interrupt priorities, worst-case blocking and memory barriers are documented per
annex. A mapped snapshot set is published by an atomic index swap after all records are
built; the timing driver never reads fields being updated.

Lease expiry runs in a deadline mechanism that remains effective during parser overload
and storage activity. Watchdog, flash/XIP stalls, DMA bus contention and multicore shared
data are analysed per annex; flash is programmed only in maintenance.

**Controller Hub.** The scheduler above runs on the network controller. Hub-link
reception and transmission use DMA and are serviced below the bus schedule, so link
activity never delays an input slot or a bus response deadline. The network controller
keeps the newest complete state per player from the link and selects it at each 1 ms
boundary; a state arriving after the boundary waits for the next cycle, and states
arriving within one cycle are coalesced to the newest. On the application processor the
input path (input subsystems, normalisation, controller management service and hub-link
service) is event-driven: a new device report produces a complete state that is sent
without waiting for a periodic tick. The input path runs at a scheduling priority above
the UI and non-critical services, on a standard kernel with SCHED_FIFO priorities; a
real-time kernel, CPU isolation or interrupt-thread tuning follows only if the
measurements `SAD-PROTO-001..003` require it (`SAD-073`). Device acquisition, application-processor processing and link
transfer together form the hub processing share of `SRS-PERF-004`.

## 7. SAD-FB-001: feedback

Console drivers queue generic events: rumble, constant force, spring, damper and
keyboard LEDs. They never write to the bus spontaneously. The adapter reports
the console's native effect richness (for example two magnitudes even when the console
motor is on/off); the hub reduces that to what the bound physical device supports and
records any loss diagnostically. The network controller polls the owner adapter every
2 ms while armed, validates session, generation, port and player, and relays each event
over the hub link; the application processor validates the current physical binding and
translates the event to the device's HID output over USB or Bluetooth, through a
device-specific handler where the device needs one (`SRS-OWN-015`):

| Event | HID output path |
|---|---|
| Rumble (two magnitudes) | Haptics page waveform intensities, or a Physical Interface Device periodic effect |
| Constant force, spring, damper | Physical Interface Device effects of the same type |
| Keyboard LEDs | LED page output report |

A device without the matching path receives nothing and the hub records a diagnostic
result rather than a false success. An event for a player whose device was removed is
discarded with a diagnostic.

Effects use bounded duration and require refresh. Zero magnitude is an explicit stop.
The application processor stops effects locally on device disconnect, on a revoke or
expiry reported by the network controller, and on loss of the hub link, without waiting
for an adapter message; an effect whose refresh is lost for any other reason lapses at
its bounded duration. While the application processor is lost, the network controller
keeps polling and acknowledging feedback and discards the events with a diagnostic
(`SAD-057`). Overflow coalesces the newest state per route and kind,
increments a counter and does not grow a queue. An event older than its duration since
the network controller fetched it is discarded wherever it waits.

**Output fence.** The application processor tags each effect it drives and each
persistent output it sets (keyboard lock LEDs) with the player's binding, the network
controller's session epoch and the route generation. A change of any of them (device
rebound, network-controller restart, owner or generation change) stops that device's
effects and restores its persistent outputs to their defaults, so a lost stop notice or
a delayed heartbeat cannot leave an effect or a lock LED from an earlier binding or owner.
The fence is checked against every network-controller heartbeat (RPN-HLP section 7.7). The PS defines event IDs and
acknowledge-on-next-poll behaviour.

## 8. SAD-PERSIST-001: configuration, storage and update

**Configuration** is a bounded, adapter-defined versioned blob in the configuration
store. A replacement is staged, validated, durably committed and then activated while
inhibited. The hub does not interpret console protocol fields in it. The adapter keeps a
last known valid configuration or enters an explicit recovery fault. User options are
small values set by OPTION and persisted in the same store.

**Accessory storage** is authoritative at the adapter. The console driver handles console
checksums, blocks, addresses and emulated-media identity. The image is held in FRAM
(`SAD-023`) on the processor that serves the console. Console writes are written through
and acknowledged to the console only after the FRAM write completes, so accessory data is
never dirty (`dirty_resources` in STATUS stays zero). The network only sees opaque
resource IDs, port bindings and bytes. Import (full replacement) requires exclusive
maintenance with no owner and a proven quiescent accessory interface; neutral buttons
alone do not mean that a console has stopped writing. Export reads either the
maintenance view or a live snapshot (`SAD-036`): the snapshot is built in FRAM region S
once the console's storage interface has been idle for the annex's quiet time, restarts
if the console writes during the copy, and stays frozen from completion until the token
is closed, so it reflects the accessory at one idle instant; a console access waits at
most one copy chunk and stays within its annex deadline.

**USB drive** (`SAD-047`). The application processor mounts a FAT32 USB flash drive on
a free USB port, when one is free (input devices take priority for the four ports,
`SAD-059`), for every operation while no owner is armed and for accessory export
also while an owner is armed (lowest priority), and uses this layout; file names derive
from the UID and resource, independently of the hub's clock
(`SAD-071`). Transfers between a file and an adapter pass through the hub link
and the network controller's management client:

| Path | Content |
|---|---|
| `RPN/CARDS/<uid>/<resource>-P<port>.BIN` | Accessory image, exactly the resource's size |
| `RPN/CONFIG/<uid>/<profile>.CFG` | Configuration blob |
| `RPN/UPDATE/<name>.RPI` | Firmware image with the update header below |
| `RPN/DIAG/<uid>-<sequence>.TXT` | Diagnostic snapshot: STATUS and every DIAGNOSTICS counter |

**Update profile** (`SAD-030`). A firmware image is a 60-byte header followed by the
image: magic `RPNI`, header version (u16), header length (u16), target hardware ID (u32,
board and processor role), version (major, minor, patch as u16), reserved (u16), image
length (u32), SHA-256 of the image (32 bytes) and the CRC-32C of the preceding header
bytes (u32). Each processor has a boot stage in protected flash that is updated only over
SWD, and two image slots. The adapter receives an image into the inactive slot in
maintenance (UPDATE), verifies the header, the hardware ID and the SHA-256, and activates
it only while the physical update enable (the recovery input) is asserted. The boot stage
then starts the new slot once as a trial; the image confirms itself after a successful
HELLO and self-test within 60 s, otherwise the watchdog resets the node and the boot
stage returns to the previous slot. The hub's network controller is updated with this
profile from an image file on the USB drive: the application processor reads the file
and sends it over the hub link, and activation requires the hub's recovery button
(`SAD-070`). The application processor's own software is updated outside this profile,
by A/B system images (`SAD-069`). The hub
updates adapters from files whose hardware ID matches an adapter's CAPS kind 2 profile:
the application processor reads the file and the network controller performs the
UPDATE transfer. A multi-processor adapter's gateway forwards each role's image over the
internal link. No signature, encryption, anti-rollback counter or OTP key is used;
debug stays enabled, so any RPN Core node can be recovered over SWD (`SAD-048`).

**Hub configuration.** The hub's persisted data (`SRS-CFG-002`) is split between the
network controller's configuration store and the application processor's eMMC as
`SAD-068` decides. On the eMMC the system images are read-only and a configuration
change is committed atomically on the writable partition, so a power loss at any
instant leaves either the previous or the new complete configuration (`SRS-CFG-001`,
`SRS-REL-005`, `SAD-069`). Persisted hub data never by itself restores live controls
(`SRS-OWN-010`).

**Application-processor start-up, update and commit** (`SAD-069`, REVIEW-002 RR-002-18).

- *Start-up milestone.* Start-up time runs from power-on to the first controller state
  from an attached controller present at the adapter's console connector. In automatic
  mode it is measured with automatic selection enabled, the console on and active and the
  controllers attached or bonded before power-on. In manual mode it is measured the same
  way, with the owner selection injected at the instant the UI first accepts input, so
  human decision time is excluded but arming is not. The target is 20 s in both modes. A
  cold boot never restores live controls without arming (`SRS-OWN-010`).
- *eMMC layout (initial budget, 8 GB).* Boot partitions A and B of 256 MiB each; root
  file systems A and B of 2 GiB each; a writable data partition of 1 GiB; an update
  staging partition of 2 GiB; the remainder unallocated as reserve. The sizes are adjusted
  to the measured image and package sizes and recorded with the image.
- *Trial boot and commit.* A new system image boots as a trial, through the Raspberry Pi
  firmware's A/B trial-boot mechanism or a boot counter; the mechanism is qualified, not
  assumed. The trial is committed only when the start-up milestone is reached and the
  link, input and UI services stay healthy for a defined period, set with the image and
  long enough to observe a service restart. A watchdog reset or a power loss during the
  trial boots the previous image.
- *Durable writes.* The data partition uses a journalling file system; every persisted
  file is written to a temporary file, flushed, renamed over the old one, and the
  directory flushed. Network-controller data (roster and automatic-selection setting) is
  written only on the network controller (`SAD-068`).
- *Schema migration.* Persisted data carries a schema version. A new image that migrates
  the data writes the new version beside the old copy and keeps the old copy until the
  image is committed; a rollback uses the old copy, so changes made during a failed trial
  are lost on rollback.
- *Power-fail points.* Abrupt power removal is qualified at each commit point (staging,
  trial boot, commit, configuration write, migration), and orderly shutdown where the UI
  offers it; no hold-up energy and no shutdown command are required (`SAD-PROTO-008`).

## 9. Adapter framework

The reusable adapter modules (codec and transport, dispatcher, session, ownership lease,
route validation and snapshot publication, configuration, storage, diagnostics, update
and display services, and the hardware abstraction) and the console-driver contracts are
specified in [RPN-AFS](AFS.md). A framework callback returns explicit
supported/unsupported/error status, never a success-shaped no-op, and the framework does
not force every console driver into a polling loop or a shared low-level PIO design.
The hub's network controller reuses the console-independent modules where applicable
(`SAD-PRP-006`, [RPN-AFS section 7](AFS.md#7-reuse-by-the-hub-network-controller)).

## 10. Fault model and trust

The bus is physically trusted. CRC addresses accidental corruption, not malicious
injection. A party on the bus can impersonate the hub; session IDs and leases are
stale-message protection, not authentication. The bus has no connection outside the
installation, and firmware activation needs a physical enable at the node (`SAD-030`).

The hub's radio is on the application processor only, and only Bluetooth is enabled:
Wi-Fi is disabled (`SAD-055`). No radio reaches the bus directly: the hub link is the
only path from the application processor into the RPN Core, and the network controller
enforces every ownership and safety rule of section 5 whatever the application
processor sends. The hub is discoverable and accepts new Bluetooth pairings only during
a pairing window started from the UI, and otherwise accepts connections only from paired
devices (`SAD-060`); inside that window it accepts any pairing method the device
supports, including legacy pairing, since many gamepads support nothing else. The
Linux image runs no network services and has SSH and console login disabled
(`SAD-055`).

Fault containment in the hub:

| Fault | Containment |
|---|---|
| UI crash, hang or restart | Controller operation continues; the UI is restarted by its service manager (`SAD-062`) |
| Controller management service or input subsystem failure | Affected players become neutral: a failed input source stops that player's states and the network controller neutralises the player after 50 ms (`SAD-078`); a failure of the whole link service is detected by heartbeat loss (`SAD-057`); the RPN Core stays safe |
| Application processor hang, reboot or power loss | Heartbeat loss at the network controller; RPN Core keeps operating; the current owner stays armed with neutral records on every port and no new owner is armed; routes resume in place when the application processor returns (`SAD-057`, `SRS-REL-003`) |
| Hub-link corruption | Message discarded by its integrity check and counted; complete states make the next message authoritative |
| Network controller reset | BOOT_GUARD and the adapters' own leases (section 5), unchanged |

Shorted transceivers, duplicate UIDs, address conflicts, inaccurate clocks and wedged
console drivers are not repaired by retransmission. Nodes fail inhibited, surface
diagnostics where possible and require recovery or re-commissioning. A bus failure does
not corrupt local console accessory data.

All behaviour is verified as stated in [SRS section 9](SRS.md#9-verification-and-traceability).

## 11. SAD-LINK-001: hub link

The hub link joins the application processor and the network controller and is the
interface between the Controller Hub and the RPN Core (`SAD-054`, `SAD-063`). It has
its own protocol and version, independent of RPN-PS: a change to either never forces a
change to the other; the hub link does not affect the PS wire version. Its
electrical boundary is `ICD-LINK-001`.

### Established characteristics

| ID | Characteristic |
|---|---|
| SAD-LINK-010 | The link protocol is specified in its own document, [RPN-HLP](HLP.md), separate from RPN-PS, with established rules, message layouts and vectors; this section and `SRS-LINK-001..007` state the requirements it meets |
| SAD-LINK-011 | Version negotiation precedes every other exchange after either side starts; a side with no common major version accepts no controller state or command and reports the mismatch |
| SAD-LINK-012 | Controller-state updates carry the complete current state of the player (or players) concerned, never individual button transitions, so any update supersedes every earlier one and a lost update is repaired by the next |
| SAD-LINK-013 | The application processor initiates a transfer promptly when new controller input arrives and otherwise only for commands, heartbeats and to collect data the network controller has signalled; there is no unnecessary periodic polling |
| SAD-LINK-014 | Every message carries a sequence number and an integrity check; a message failing either check is discarded and counted, never partially applied |
| SAD-LINK-015 | Both sides send heartbeats; each side detects loss of the other within a bounded time and reports it (`SAD-057`, `SRS-LINK-005`) |
| SAD-LINK-016 | The application processor reaches the link only through the hub-link service's software abstraction (`SAD-064`); the network controller reaches it only through its link endpoint |

### Message categories

"Initial" categories are those set by the project owner for the link; "derived"
categories are needed so that existing requirements remain satisfied with the hub split
into two processors. Both are part of the link (project owner, 2026-12-11).

| Category | Direction | Content | Basis |
|---|---|---|---|
| Version negotiation | Both | Link protocol versions and the capabilities of each side | Initial |
| Controller state | Application processor to network controller | Complete state per player: device present or absent and one generic record ([RPN-HLP section 7.2](HLP.md#72-hlp-data-state-state)) | Initial |
| Device connection | Application processor to network controller | Device connected, disconnected or replaced for a player, with the capabilities that route validation needs | Initial |
| Configuration commands | Application processor to network controller | Owner selection and release, player assignment and route intent, mapping choices, approvals and source masks (`SAD-068`); user options; roster changes, add adapter and enumeration; automatic-selection setting; replies with result | Initial |
| Network status and diagnostics | Network controller to application processor | Roster and node states, activity, owner and armed state, CAPS and adapter descriptors, STATUS and DIAGNOSTICS counters, bus and link error counters, faults | Initial |
| Heartbeat | Both | Liveness and the sender's state summary | Initial |
| Feedback | Network controller to application processor | Validated feedback events with player, port and generation, and revoke or expiry notices (`SAD-FB-001`) | Derived: `SRS-OWN-011`, `SRS-OWN-015` |
| Management transfers | Both | PROMPT requests; storage, configuration and update data between the USB drive and adapters; network-controller update images (`SAD-070`) | Derived: `SRS-CFG-004`, `SRS-NET-015`, `SRS-UI-007`, `SRS-UPD-005`, `SRS-UPD-006` |

### Transfer model and timing

With the SPI physical layer (`SAD-075`) every transfer is started by the
application processor as master. It starts one when a new controller state is ready,
when it has a command or heartbeat to send, and when the network controller asserts the
data-ready signal to report feedback, a status change, diagnostics or a management
reply. Controller-state transfers have priority over every other category at both ends.
The latency from a complete state at the application processor to its availability at
the network controller is part of the hub processing share of `SRS-PERF-004` and is
measured (`SAD-PROTO-004`). Framing, message sizes, full-duplex use, command
acknowledgement and retry, flow control and liveness are specified in
[RPN-HLP](HLP.md) (`SAD-074`).

### Initial sequence (informative)

```text
application processor                         network controller
        |                                             | runs RPN Core from reset:
        |                                             | BOOT_GUARD, roster scan, NO_OWNER
        | --- version negotiation ------------------> |
        | <-- versions, capabilities ---------------- |
        | <-- network status (roster, nodes, owner) - |   (data-ready asserted)
        | --- configuration: players, routes, ------> |
        |     owner selection                         | PREPARE, ARMING, ACTIVE
        | --- controller state (complete) ----------> | newest state per player,
        | --- controller state (complete) ----------> | sent at each 1 ms boundary
        | <-- feedback event ------------------------ |   (data-ready asserted)
        | --- heartbeat ----------------------------> |
        x  application processor stops               |
                                                      | heartbeat loss detected:
                                                      | owner kept, neutral states (SAD-057)
```

## 12. Open engineering decisions and validation

### Open decisions

Each open decision blocks the activity named; none implies an implementation.

| ID | Open decision | Known options or constraints | Blocks |
|---|---|---|---|
| SAD-OPEN-001 | Closed on 2026-12-11 by `SAD-055` and `SAD-069` (trimmed Raspberry Pi OS Lite); the boot-time target moved to `SAD-OPEN-013` | - | - |
| SAD-OPEN-002 | Closed on 2026-12-16 by `SAD-073` | - | - |
| SAD-OPEN-003 | Closed on 2026-12-16 by `SAD-059`: VIA VL805 | - | - |
| SAD-OPEN-004 | Closed on 2026-12-16 by `SAD-049`: 12 V, 3 A, 5.5 x 2.1 mm centre positive; to be confirmed by `SAD-PROTO-007` | - | - |
| SAD-OPEN-005 | Closed on 2026-12-17: Bluetooth reference devices added to the acceptance corpus (`SAD-MAP-001`) | - | - |
| SAD-OPEN-006 | Closed on 2026-12-11 by `SAD-067`: Bluetooth input has relaxed timing; its loss-detection time and latency are measured and reported | - | - |
| SAD-OPEN-007 | Closed on 2026-12-16 by `SAD-074`: 10 ms heartbeat, 50 ms loss detection | - | - |
| SAD-OPEN-008 | Closed on 2026-12-11 by `SAD-062`: the UI is required for setup; no other means of selection is provided besides automatic selection | - | - |
| SAD-OPEN-009 | Closed on 2026-12-17: RPN-HLP layouts confirmed, detailed and given vectors; link allocation `SAD-077` | - | - |
| SAD-OPEN-010 | Closed on 2026-12-16 by `SAD-075` | - | - |
| SAD-OPEN-011 | Closed on 2026-12-11 by `SAD-070`: update over the hub link | - | - |
| SAD-OPEN-012 | Closed on 2026-12-16 by `SAD-069`: SWUpdate, SHA-256, no signature | - | - |
| SAD-OPEN-013 | Closed on 2026-12-16 by `SAD-069`: 20 s from power-on | - | - |
| SAD-OPEN-014 | Closed on 2026-12-16 by `SAD-055` and `SAD-060` | - | - |
| SAD-OPEN-015 | Closed on 2026-12-11 by `SAD-068` | - | - |
| SAD-OPEN-016 | Closed on 2026-12-16 by `SAD-045`: PS CAPS kind 6, wire version 1.1 | - | - |
| SAD-OPEN-017 | Closed on 2026-12-11 by `SAD-072`: no status indicators | - | - |
| SAD-OPEN-018 | Closed on 2026-12-11 by `SAD-071`: battery-backed real-time clock | - | - |
| SAD-OPEN-019 | Closed on 2026-12-11 by `SAD-061`: 5-inch Touch Display 2; mounting moved to `SAD-OPEN-021` | - | - |
| SAD-OPEN-020 | Closed on 2026-12-16: `ICD-PLAT-001` and `ICD-PLAT-002` updated | - | - |
| SAD-OPEN-021 | Refinement of the hub mechanical baseline | Decided: fan cooling, externally accessible service port, external antenna (`SAD-076`); baseline `SAD-PRP-012`. Open: enclosure drawings, display bezel, vent and fan placement, antenna position, and fan-curve values confirmed by thermal measurement | Hub mechanical design |

### Prototyping and validation

| ID | Activity | Evidence produced | Informs |
|---|---|---|---|
| SAD-PROTO-001 | USB input latency on the application processor: report arrival to a complete state ready for the link, for gamepads, fight sticks, wheels, keyboards and mice, under CPU, eMMC, USB, UI and radio load | Median, 99th, 99.9th percentile and maximum | `SAD-073`, `SRS-PERF-007` |
| SAD-PROTO-002 | Bluetooth Classic and BLE input latency, jitter, reconnection time and loss-detection time, under the same load | As above, plus reconnection and loss-detection times | `SAD-067`, `SRS-IN-023`, `SRS-IN-024` |
| SAD-PROTO-003 | Scheduling jitter of the input path with candidate kernels and configurations | Wake-up latency distributions under load | `SAD-073` |
| SAD-PROTO-004 | Hub link at about 8 MHz: throughput, transfer latency, data-ready latency, DMA operation, chip-select framing, error rate with the application processor loaded; maximum inter-transfer gap and set-up overheads against the RPN-HLP overhead budget | Transfer latency distribution per entry; maximum gap and overheads; error counts | `SAD-075`, `SAD-077`, `ICD-VER-032` |
| SAD-PROTO-005 | End-to-end added latency from a device report at the application processor to installation at the adapter (`SRS-PERF-004`) with the two-processor hub | 99.9th percentile and maximum per device class | `SRS-PERF-004`, `SAD-066` |
| SAD-PROTO-006 | Fault injection: kill the UI, kill the controller service, hang, reboot and power-cycle the application processor, corrupt and stall the link | No interruption of the RPN Core; no state stays live after loss; detection times | `SAD-074`, `SRS-REL-003`, `SRS-REL-004`, `ICD-VER-033` |
| SAD-PROTO-007 | Hub power measurement: CM4 under load with radios, display, USB devices and NET_PWR | Current at each rail, worst case | Confirms `SAD-049` |
| SAD-PROTO-008 | Startup time and power-loss robustness: start-up milestone of section 8 in the automatic and the manual fixture; repeated power removal at each commit point of section 8 (staging, trial boot, commit, configuration write, migration) and during boot; trial-boot mechanism qualification | Time to the start-up milestone; no corrupted configuration; previous image booted after a failed trial | `SAD-069`, `SRS-REL-005` |
| SAD-PROTO-009 | Feedback path: adapter event to HID output over USB and Bluetooth; stop on revoke, device loss and link loss | Latency and stop-time measurements | `SAD-FB-001`, `SRS-V-008` |

## Appendix A - Revision impact of the Controller Hub (informative)

This appendix records how revision 0.3 affects the earlier design. The authoritative
text is in the sections and documents named.

### A.1 Obsolete and withdrawn

| Earlier element | Status | Replacement |
|---|---|---|
| `SAD-020` hub USB host on the RP2350 behind a hub IC | Withdrawn | `SAD-059` (PCIe USB host controller) |
| `SAD-046` colour display and four buttons | Withdrawn | `SAD-061`, `SAD-UI-001` |
| Single-RP2350 hub component model (`SAD-COMP-HUB`) | Replaced | Two-processor model (`SAD-COMP-HUB`, `SAD-LINK-001`) |
| Hub as an RP2350 in `SAD-004`, `SRS-HW-005` | Replaced | RP2350 rule scoped to the RPN Core; CM4 application processor (`SAD-055`) |
| "A device needing a vendor class driver, initialisation handshake or authentication is not supported" (`SAD-022`, `SRS-IN-012`) | Replaced | Linux kernel HID drivers on the application processor (`SAD-022`, `SAD-MAP-001`) |
| Hub colour LCD, four buttons, single-RP2350 resource budget (`ICD-HUB-001`) | Replaced | Two-processor hub baseline, provisional network-controller budget |
| Hub 5 V USB Type-C input without Power Delivery, budget closing at 2.92 A (`ICD-PWR-001`, `SAD-049`, `SRS-HW-007`) | Withdrawn | 12 V, 3 A DC barrel jack (`SAD-049`) |
| One end-to-end latency bound for every device class (`SRS-PERF-004`) | Narrowed to USB devices | Bluetooth relaxed: measured and reported (`SAD-067`, `SRS-IN-024`) |
| Hub persistent data in an I2C store only (`SRS-CFG-003`, `ICD-STO-001`) | Replaced | Network-controller store plus application-processor eMMC (`SAD-068`) |
| Hub firmware updated by the RP2350 update profile only (`SRS-UPD-006`) | Replaced | Network controller keeps the profile, delivered over the hub link (`SAD-070`); application processor A/B images (`SAD-069`) |
| RP2350-E12 mitigation for the hub's USB host (`ICD-PLAT-001`) | No longer applies to the hub | Still applies to Original Xbox processors |

### A.2 Revised, intent retained

`SAD-001` (applies to both hub processors), `SAD-018` (RPN Core scope), `SAD-027`
(eMMC added), `SAD-029` (stored by the application processor), `SAD-030` and `SAD-048`
(RPN Core scope; application processor open), `SAD-047` (USB drive on the application
processor), `SAD-049` (hub supply upgraded), `SAD-R-008`, `SAD-MAP-001`
(transports and handlers), `SAD-UI-001` (touchscreen), `SAD-SCHED-001`, `SAD-FB-001`,
`SAD-PERSIST-001` and section 10 (two-processor hub), the hub-related SRS requirements
listed in the SRS change history, and `ICD-USB-001`, `ICD-PWR-001`, `ICD-HUB-001`,
`ICD-STO-001`, `ICD-VER-018` and `ICD-VER-025`.

### A.3 Unchanged

| Area | Elements |
|---|---|
| Wire protocol | RPN-PS in full, except the backward-compatible wire minor 1.1 that adds CAPS kind 6 for console names (`SAD-045`): framing, transactions, timing, discovery, ownership, input records, services and vectors |
| Bus physical layer and harness | `SAD-012`, `SAD-021`, `SAD-025`, `ICD-NET-001`, `ICD-NET-002`; the hub's network controller remains the isolated bus master with termination, bias and NET_PWR |
| Ownership safety | `SAD-OWN-001` policy and states, `SAD-002`, `SAD-008`, `SAD-015`, `SAD-028`, `SAD-033`, `SRS-OWN-*` |
| Adapters | `SAD-COMP-ADAPTER`, `SAD-ADAPT-001`, `SAD-003`, `SAD-005` to `SAD-011`, `SAD-016`, `SAD-019`, `SAD-024`, `SAD-026`, `SAD-031`, `SAD-050`, RPN-AFS contracts, every console annex |
| Input model and coverage | `PS-DATA-INPUT`, `SAD-MAP-002`, `SAD-MAP-003`, `SAD-038` to `SAD-044`, `SAD-052`, `SAD-053`; four players |
| Accessory storage | `SAD-009`, `SAD-017`, `SAD-023`, `SAD-032`, `SAD-034`, `SAD-036`, `SAD-042`, `SAD-051` |
| Discovery and commissioning | `SAD-014`, `SAD-035` |
| Displays | `SAD-045`, `SAD-DISP-001` (adapter display; hub generic-terms rule) |
| Latency bounds | `SRS-PERF-001`, `SRS-PERF-002`, `SRS-PERF-005`, `SRS-PERF-006` (reference point of `SRS-PERF-001` clarified as the network controller) |
| Trust posture of the bus | `SAD-030` bus posture, `SRS-NET-014` |

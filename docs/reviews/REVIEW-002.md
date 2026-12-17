# Review record REVIEW-002

| Field | Value |
|---|---|
| Date | 2026-12-17 |
| Reviewer | Specification reviewer (AI assistant) |
| Process | [RPN-RVP](../REVIEW-PROCESS.md) revision 0.3 |
| Reviewed commit | `955d7e65ffda9cd897364361379994c139831dd0`; `git status --porcelain=v1 --untracked-files=all` was empty at entry |
| Documents and revisions | Inventory below; 5,955 lines, 473,158 bytes of Markdown |
| Owner constraints this cycle | See section 1; the 2026-12-11 through 2026-12-17 decisions are the baseline, not proposals to reopen |
| Phases performed | 1–9 in order; see section 6 for scope and limitations |
| Trigger | Platform change to the Controller Hub and independent RPN-HLP; PS wire minor 1 adds CAPS kind 6 |

## 1. Summary and counts (by severity and category)

The split is consistent at the architectural level. It does not yet specify a safe,
interoperable fault boundary in all states, or establish that the revised hub meets its
timing and electrical targets. This is a review, not a design acceptance or permission to
connect original hardware. RVP section 9 exit criteria are **not met**.

| Severity | Correction | Decision | Question | Enhancement | Total |
|---|---:|---:|---:|---:|---:|
| S1 Blocker | 2 | 2 | 0 | 0 | 4 |
| S2 Major | 7 | 3 | 4 | 0 | 14 |
| S3 Minor | 3 | 0 | 2 | 1 | 6 |
| S4 Editorial | 1 | 0 | 0 | 0 | 1 |
| **Total** | **13** | **5** | **6** | **1** | **25** |

**Owner constraints.** RP2350-family processors throughout the RPN Core; wireless CM4
with 1 GB RAM and 8 GB eMMC as hub application processor (AP). Linux stays out of
the bus real-time domain. The network controller (NC) owns the bus and live ownership
and persists the roster and automatic-selection setting; the AP owns device handling,
user intent, UI and its persisted share (`SAD-068`). If only the AP is lost, the NC keeps
the owner armed with neutral input on every port, with no new owner (`SAD-057`). Bluetooth
input timing is relaxed, not bus timing or ownership (`SAD-067`). Use the 12 V 3 A
centre-positive barrel supply (`SAD-049`); disable Wi-Fi (`SAD-055`); retain the
0.3 ms normal/0.6 ms active-management link allocations inside the 1 ms hub-processing
target (`SAD-077`). Also retained: VL805/four switched ports, separate native CM4
USB service port, official 5-inch touchscreen and no indicators, fan/external antenna,
battery-backed RTC, Linux HID/BlueZ and UI pairing window, A/B SWUpdate and SWD/USB
recovery, independent SPI link version 1.0, PS 1.1 and inherited minor 0 behaviour.

| Document | ID | Revision | Status | Date | Bytes | Companions |
|---|---|---|---|---|---:|---|
| [SRS](../SRS.md) | RPN-SRS | 0.3 | Draft for review – architecture revision (Controller Hub) | 2026-12-17 | 65,762 | Other five specifications |
| [ICD](../ICD.md) | RPN-ICD | 0.3 | Draft for review – architecture revision (Controller Hub) | 2026-12-17 | 101,795 | Other five specifications |
| [SAD](../SAD.md) | RPN-SAD | 0.3 | Draft for review – architecture revision (Controller Hub) | 2026-12-17 | 108,933 | Other five specifications |
| [PS](../PS.md) | RPN-PS | 0.3 | Draft for review – architecture revision (Controller Hub) | 2026-12-16 | 115,647 | Other five specifications |
| [AFS](../AFS.md) | RPN-AFS | 0.3 | Draft for review – architecture revision (Controller Hub) | 2026-12-12 | 14,759 | Other five specifications |
| [HLP](../HLP.md) | RPN-HLP | 0.3 | Draft for review | 2026-12-17 | 46,645 | Other five specifications |
| [README](../../README.md) | No assigned ID | No own revision | Repository overview; no declared status field | No own date | 4,194 | Six specifications and RVP in separate tables |
| [Review process](../REVIEW-PROCESS.md) | RPN-RVP | 0.3 | Working process document – not an engineering specification | 2026-12-12 | 15,423 | Six specifications and README |

## 2. Verified without remark

- The owner/platform split and document authority are reflected in SRS sections 1–2,
  SAD sections 1 and 4, ICD sections 1 and 9, HLP sections 1–2, AFS section 7 and
  README. PS remains a Core protocol; AFS reuse does not make the NC a console adapter.
- The [local link and anchor check](REVIEW-002/check_links.py) found 79 targets and no
  failures; both external README tooling links returned HTTP 200. Each engineering
  specification lists the other five; the README tables
  list all six and distinguish PS 1.1 from HLP 1.0. `SRS` section 1 declares `HLP-*`;
  `SAD-020` and `SAD-046` occur as withdrawn/history, not live requirements. Old
  USB-C 5 V supply, four-button/colour LCD, single-RP2350 hub and PS 1.0 baseline
  wording in the change history or explicit supersession/compatibility notes is
  not stale. The active USB-C receptacle is for service, not supply.
- All 15 HLP appendix A messages independently encode to the stated bytes and CRCs.
  The PS bootstrap and appendix A supply 96 minor-0 decoded/COBS pairs; header version,
  payload lengths, old CAPS kinds, CRCs and framing match. The CRC-32C check is
  `E3069283`. This is codec evidence, not execution of a PS 1.0 implementation.
- HLP inventory: header offsets 0/1/2/4/6, payload at 8, check at `8+n`; 12 bytes
  overhead. Payloads: IDLE 0, HELLO 20, heartbeat 4/16, STATE 6 plus entries of
  5/13/31/45, DEVICE 21–53, COMMAND 4 plus arguments, REPLY 6 plus result,
  NOTIFY 1/3/7/9, FEEDBACK 17, STOP 2. Four pressure states give 186 payload/198
  total; the envelope permits 268 bytes (256 payload); the defined service carrier
  with a 192-byte body reaches 210 total each way. `READ_NETWORK_STATE` reaches
  145 total. At 8 MHz the nominal wire times are the same numbers in microseconds.
- Nominal HLP layouts yield 296 µs (`78+20+198`) and 556 µs (`268+20+268`),
  leaving 4 and 44 µs respectively against the two link allocations and 700 and
  400 µs for AP processing within 1 ms. The calculations do not prove scheduler
  or physical timing; see RR-002-05. Timestamp wrap is 71.583 min. At 1,000
  messages/s a link sequence wraps in 65.536 s with a 32.768 s half-range;
  PS transaction IDs last 24.855 days at 2,000 exchanges/s unless rolled earlier.
- PS 22-byte header plus 4 CRC and COBS/delimiter produces 220 wire bytes for
  the 192-byte payload maximum. Largest INPUT uses 217/53 bytes and takes
  462.5/496.25 µs (success/timeout), leaving 503.75 µs after a timeout.
  Slowest listed non-INPUT timeout is WRITE at 500 µs (3.75 µs remaining if
  admitted after timed-out INPUT; normally excluded while armed). Live READ
  takes 473.75 µs on timeout (30 µs remaining); FEEDBACK and STATUS take 265
  and 260 µs. A 32/128 KiB export has 180/717 chunks, or 720/2,868 ms at 4 ms
  per chunk before open/close overhead. The 150 MHz UART divider is exactly
  `1+11/64`; opposite ±100 ppm endpoints differ by 200.020 ppm, about 0.25 ns
  per 125 ns bit. Slow lease plus neutralisation is 102.020 ms versus 103 ms;
  the fast 110 ms guard is 108.911 ms, and the fast 2 ms drain is 1.980 ms
  versus 1.010 ms for a slow 1 ms declared bound. This assumes a functioning
  adapter that meets its own declared neutralisation bound.
- CAPS kind 6 uses 3 echo bytes, 5 fixed entry bytes and 1–32 UTF-8 bytes:
  payload 9–40 (not near 192), indexes 0–1023 fit `u16`, and the NC can stop
  at 1024 without issuing index 1024 as an end probe. Minor 0 still refuses
  kind 6. The maximum **wire** response is 68 bytes; see RR-002-10.
- GPIO and DMA counts on the proposed NC are 15/30 (17/30 with both supply
  inputs) and 6/16; PIO and USB use zero. Its two PL011s are occupied. Annex
  resource arithmetic, nominal NET_PWR sizing and the power sum are reproduced in
  [recompute.py](REVIEW-002/recompute.py). The hub estimate is 23.5515 W on the
  5 V rail, 26.1683 W/2.1807 A at nominal input, 72.69% of 36 W. The spreadsheet
  rounds intermediate rows; 73% is a sound estimate, not worst-case evidence.
- The remaining open register row `SAD-OPEN-021` names **Hub mechanical design**.
  HLP-OPEN-001 through 021 are closed; the HLP prototype remains an evidence gate,
  not an open architecture decision.

## 3. Remarks

### Ownership, protocol and scheduling

#### RR-002-01 — Valid traffic can keep stale controls live

| Locations | RPN-HLP §§5–7 (`HLP-STA-003`, `HLP-STS-003`, DEVICE, AP HEARTBEAT); RPN-SAD `SAD-057`, §10; RPN-SRS `SRS-IN-013`, `SRS-REL-003/004`, `SRS-V-016` |
|---|---|
| Category | Correction |
| Severity | S1 |
| Blocks | Armed play through the hub link |

**Remark.** A lost disconnect leaves the old binding live: absent STATE with the new
binding is ignored, and valid IDLE/other messages keep the link alive. An NC heartbeat
can repair it eventually, but is suppressed by other NC traffic. Separately, a wedged
input producer can leave the link service transmitting valid messages indefinitely;
the AP health bits explicitly never affect NC behaviour. Neither case guarantees
neutralisation, and USB's post-detection NC-to-adapter bound is 2 ms, not another
10–50 ms.

**Suggested solution.** Specify bounded per-player source health/freshness distinct
from link liveness (an unchanged healthy device is not stale), and a fail-neutral,
loss-recoverable unbind/replacement rule that does not authorise the new device before
validation. Define which AP failure invalidates all versus one player. Test held
non-neutral input with continuing unrelated traffic and dropped DEVICE/STATE.

**Owner response:**

**Resolution:**

#### RR-002-02 — An AP timeout or boot GPIO can reset a healthy NC

| Locations | RPN-HLP §§3, 6, 8; RPN-SAD `SAD-057/075`; RPN-ICD `ICD-LINK-001`, `ICD-VER-033`; RPN-SRS `SRS-REL-003` |
|---|---|
| Category | Decision |
| Severity | S1 |
| Blocks | Enabling NC_RESET on a hub with live ownership |

**Remark.** A communication timeout plus 1 s of failed renegotiation cannot
distinguish a failed NC from an AP-side link fault while the NC safely renews the
lease. A UI decision based on an old `armed=0` is also not a safe interlock.
An off-when-unpowered open-drain driver alone says nothing about a reset, boot or
stuck AP output. Asserting RUN in those cases breaks SAD-057.

**Suggested solution.** Decide on NC-independent reset authorization that cannot
interrupt a live NC merely because AP communication failed. If that cannot be
established, leave recovery to explicit physical service; qualify boot defaults,
glitches, stale UI status, persistent link failure and a powered but hung AP.

**Owner response:**

**Resolution:**

#### RR-002-03 — AP loss during an ownership transition

| Locations | RPN-SAD `SAD-057/068`, `SAD-OWN-001`; RPN-HLP `HLP-STA-004`, SELECT_OWNER, SET_ROUTES; RPN-SRS `SRS-REL-003` |
|---|---|
| Category | Decision |
| Severity | S1 |
| Blocks | Enabling route changes, automatic selection or owner switches in operation |

**Remark.** At AP loss an accepted SELECT_OWNER can be releasing an owner or awaiting
ARM, and automatic activity policy can be releasing the current owner. Keeping that
owner armed and arming no new one cannot be applied retroactively to a REVOKE/ARM
already on the bus. There is no precedence/reconciliation rule at those boundaries.

**Suggested solution.** Define the loss linearisation point and allowed actions in
every NC state, including an in-flight ARM of uncertain outcome and partial multi-port
SET_ROUTES. Preserve a demonstrably armed owner with neutral controls; resolve
uncertainty safely before accepting live state or any new intent. Include loss during
each transition in fault tests.

**Owner response:**

**Resolution:**

#### RR-002-04 — Xbox broken-forwarding neutralisation and INPUT deadline

| Locations | RPN-ICD Annex J, `ICD-VER-016`; RPN-SAD `SAD-031/050`; RPN-PS §§4, 6; RPN-SRS `SRS-OWN-009/013`, `SRS-PERF-006` |
|---|---|
| Category | Correction |
| Severity | S1 |
| Blocks | Connecting the original Xbox adapter to a console for live qualification |

**Remark.** The declared 500 µs neutralisation bound includes a broken-link watchdog
that itself waits 500 µs, leaving zero time to replace the queued USB report.
Three serialized 32 µs leaf records already take 96 µs before confirmations or
processing; a 150 µs forwarding wait cannot happen before a 100 µs bus response.

**Suggested solution.** Use a measured worst-case watchdog-plus-endpoint bound below
1 ms. Define the ACK/atomic-install contract so it meets the bus deadline without
claiming a leaf was already updated when unconfirmed; validate partial forwarding,
all ports, queued endpoints and late/missing leaf responses.

**Owner response:**

**Resolution:**

#### RR-002-05 — HLP timing estimates do not close both profiles

| Locations | RPN-HLP `HLP-PHY-001`, `HLP-FRM-004/005`, `HLP-TRN-001/002`, §8; RPN-SAD `SAD-073/077`; RPN-SRS `SRS-PERF-004`, `SRS-V-007/017` |
|---|---|
| Category | Correction |
| Severity | S2 |
| Blocks | Freezing Linux/SPI scheduling and claiming the 0.3/0.6 ms allocations |

**Remark.** A minimum 20 µs gap is not a maximum; normal has only 4 µs for
additional AP wakeup, CS setup/gap and controller overhead. A complete STATE following
the start of the 145 µs READ_NETWORK_STATE reply takes at least 363 µs in that
sequence. HLP excludes the read from normal, SAD-077 does not, and HLP automatically
requests it after a sequence gap or roster change. HLP's newest-entry timestamp also
does not bound the age of an older entry in the same transfer.

**Suggested solution.** Keep both allocations. Define admission/splitting of long
reads and control/padding limits, scheduling delay and maximum gap, and measure from
each completed sample with correlated clocks. Specify transient error/reconciliation
handling and the required end-to-end pass bound under both traffic profiles.

**Owner response:**

**Resolution:**

#### RR-002-06 — HELLO has no unambiguous restart handshake

| Locations | RPN-HLP `HLP-FRM-004/005`, `HLP-TRN-006`, `HLP-STA-001/002/007`, §§6–7; RPN-SRS `SRS-LINK-001`, `SRS-REL-003` |
|---|---|
| Category | Correction |
| Severity | S2 |
| Blocks | Implementing interoperable boot, restart and version negotiation |

**Remark.** An unannounced HELLO is longer than the 12-byte discovery transfer. A
received HELLO whilst UP always elicits another HELLO and clears session state;
two peers reaching UP at different times can treat the answer as another restart.
There is no epoch/ack discriminator, and a quick NC reset with a valid HELLO
inside 50 ms need not take the specified LOST path. AP adoption is specified
only after AP restart. A rebooted AP also sends DEVICE only for present players,
leaving no explicit reconciliation of absent players' old bindings.

**Suggested solution.** Specify bootstrap sizing, session establishment with
unambiguous restart/ack handling, cache/binding invalidation and an all-player fresh
reconciliation for either reset, with held effects stopped on a new NC epoch.
Test a lost final HELLO, reordered/duplicate HELLO and disjoint minor ranges.

**Owner response:**

**Resolution:**

#### RR-002-07 — Command cache does not define BUSY, rollover or ambiguous completion

| Locations | RPN-HLP `HLP-TRN-004..006`, §7.4, `HLP-V-001`; RPN-PS `PS-TRANSACTION` |
|---|---|
| Category | Correction |
| Severity | S2 |
| Blocks | Implementing retry and persistent-command clients |

**Remark.** Caching BUSY under the repeated ID can make every retry BUSY forever;
not caching it needs an explicit rule. No rule binds a cached/in-flight ID to exact
request bytes, distinguishes old IDs from new after rollover, or reconciles completion
after a timeout, abandoned command or new HELLO. A 50 ms operation budget can also
expire before the first retry of a lost reply.

**Suggested solution.** Specify the non-admitted BUSY path; distinguish executing,
final and indeterminate outcomes; reject stale or conflicting requests; define
ID exhaustion and recovery; separate execution deadline from retransmission budget.
For effects surviving a link session, reconcile durable state rather than assume
failure or replay blindly. Qualify “exactly once” to the states where it is provable.

**Owner response:**

**Resolution:**

#### RR-002-08 — NC update loses its ACTIVATE result across reset

| Locations | RPN-HLP §§6, 7.4 (`NC_UPDATE`), 7.8; RPN-PS `PS-SVC-UPDATE`; RPN-SAD `SAD-030/070`; RPN-SRS `SRS-UPD-006`, `SRS-V-012` |
|---|---|
| Category | Correction |
| Severity | S2 |
| Blocks | NC firmware update from the UI |

**Remark.** Losing ACTIVATE's OK and then receiving HELLO discards both the HLP
reply cache and the session-local PS-style token. Reset cause 3 means software reset,
not proof a specific image booted and was confirmed. Also, the adapter's UPDATE
maintenance admission is inherited without an NC-local equivalent being defined.

**Suggested solution.** Define NC-local maintenance entry/exit, pre-activation reply
ordering, and a queryable durable image/slot/trial outcome after reboot. Never infer
success or reissue ACTIVATE automatically from reset cause. Sample and independently
enforce the physical enable at activation; test absent button, lost replies, power
cuts, trial rollback and successful confirmation.

**Owner response:**

**Resolution:**

#### RR-002-09 — Management admission/cleanup across owner and link changes

| Locations | RPN-HLP §§5, 7.4, 7.8; RPN-PS §§7–8; RPN-SAD `SAD-017/036/057/068`; RPN-SRS `SRS-CFG-004` |
|---|---|
| Category | Decision |
| Severity | S2 |
| Blocks | Concurrent live export, automatic selection and maintenance |

**Remark.** A per-command `STATE` check can refuse the next chunk or CLOSE once
the owner or the controller state changes, or the AP disappears. No AP-level
operation owns the NC's management admission, token/cleanup or arbitration
with automatic selection. `NODE_SERVICE` distinguishes live READ but does not
give the same permission to the OPEN/QUERY/CLOSE envelope needed to perform it.

**Suggested solution.** Define a lifecycle for admitted management operations,
including which phases can survive an owner change, the limited cleanup operations
the NC can perform without AP intent, token reconciliation and error surfacing.
Cover stop-and-wait interruption in STAGING, WORKING, live READ and CLOSE.

**Owner response:**

**Resolution:**

#### RR-002-10 — PS CAPS minor 1 exceeds the Fast-class margin

| Locations | RPN-PS `PS-TIMING`, CAPS, §9; RPN-SAD `SAD-013/045`; RPN-SRS `SRS-UI-003`, `SRS-V-004` |
|---|---|
| Category | Correction |
| Severity | S2 |
| Blocks | Implementing PS 1.1 CAPS and scheduler admission |

**Remark.** The 68-byte reply takes 85 µs. At latest start the stated 25 µs
margin needs at least 210 µs; placing all CAPS in the 200 µs class leaves 15 µs.
SAD-013 still unconditionally says 64 entries. PS both requires NOT_FOUND to
terminate and prohibits probing index 1024 on a full kind-6 list.

**Suggested solution.** Give kind 6 an explicit suitable timeout (existing Short
class gives 363.75 µs including request and guard and still fits after maximum INPUT),
preserve minor 0, stop at the bound without a terminator probe, and add positive
minor-1 boundary vectors/tests for 32-byte names and a full list, plus rejection
under minor 0 and invalid UTF-8/duplicate keys.

**Owner response:**

**Resolution:**

### Electrical, platform and product integration

#### RR-002-11 — Four USB controllers plus drive require an explicit topology

| Locations | RPN-ICD `ICD-USB-001`, `ICD-HUB-001`, `ICD-VER-018/019`; RPN-SAD `SAD-059`; RPN-SRS `SRS-SYS-002`, `SRS-CFG-004` |
|---|---|
| Category | Decision |
| Severity | S2 |
| Blocks | Finalising hub I/O topology and USB qualification fixture |

**Remark.** There are four switched downstream ports, but ICD-VER-018 requires
four HID devices with a flash drive attached. SRS-CFG-004 stipulates a free port
for USB media and permits live export. A hub is mentioned but none is specified
for the mandatory fixture, including its power and low/full-speed behaviour.

**Suggested solution.** Keep four VL805 root ports. Specify the supported/tested
powered downstream topology for concurrent operation, or reconcile test and usage
constraints explicitly with the owner. Define power, overcurrent isolation,
hot-plug and bandwidth for the selected fixture.

**Owner response:**

**Resolution:**

#### RR-002-12 — The 73% estimate is not a worst-case input qualification

| Locations | RPN-ICD `ICD-PWR-001`, `ICD-NET-002`, `ICD-VER-025`; RPN-SAD `SAD-049`, `SAD-PROTO-007`; RPN-SRS `SRS-HW-007` |
|---|---|
| Category | Question |
| Severity | S2 |
| Blocks | Selecting and qualifying the hub's input protection and 5 V converter |

**Remark.** CM4 1.4 A is typical, the aggregate NC/VL805/fan number is an
estimate, and minimum adapter voltage, overvoltage stimulus and buck efficiency
at worst load are unspecified. Simultaneous VBUS inrush, fan start and NET_PWR
current limit are not represented. A 5 V fault can reach the console bus through
its converter even though the console rails remain isolated.

**Suggested solution.** Keep 12 V/3 A and specify the allowable input range and
fault-test envelope (including reverse polarity, duration, current and recovery).
Obtain worst-case component budgets; measure rail regulation, transients, fault
isolation and temperature from minimum input through startup and hot-plug.

**Owner response:**

**Resolution:**

#### RR-002-13 — Partial-power behaviour needs a complete hub interface contract

| Locations | RPN-ICD `ICD-LINK-001`, `ICD-UI-001`, `ICD-VER-032/033`; RPN-HLP §§3–4; RPN-SAD `SAD-061/075/076` |
|---|---|
| Category | Question |
| Severity | S2 |
| Blocks | Hub schematic/layout sign-off |

**Remark.** Mode 3, DMA, DATA_READY and NC_RESET driver intent are given, but
not the SPI/GPIO voltage-domain strap, pull ownership or safe state by power
combination for all pins (including UART and MISO). ICD-VER-033 tests only AP
loss where allowed, although the contract is bidirectional. The display row
does not specify which CM4 DSI connector and associated touch I²C/control
signals are wired or how panel faults stay out of the input path.

**Suggested solution.** Make a pin/power-state table with idle pulls, leakage
and timing limits, reset defaults, clamps/current path and permitted drivers.
Define display connector/pinout, control bus, device-tree mapping and cable;
verify both partial-power directions, floating inputs, UART logging and short/
disconnected display without loss of input.

**Owner response:**

**Resolution:**

#### RR-002-14 — Accessible CM4 USB does not by itself select USB boot

| Locations | RPN-ICD `ICD-HUB-001`, `ICD-PLAT-002`; RPN-SAD `SAD-059/069/072/076`; RPN-SRS `SRS-HW-010`, `SRS-V-012`; CM4 datasheet §4.4/p. 26 |
|---|---|
| Category | Correction |
| Severity | S2 |
| Blocks | Freezing CM4 service connector and recovery mechanism |

**Remark.** The native USB port is accessible, but recovery of unbootable eMMC
needs a documented way to select USB boot (`RPI_nBOOT` low within 2 ms of +5 V
rising). The only specified button is reserved for NC recovery. USB-C device
role, VBUS sensing and prevention of reverse supply via the service cable are
not specified.

**Suggested solution.** Define a protected service strap or equivalent hardware
sequencing usable without Linux and without changing the NC button's meaning.
Specify USB-C role/power wiring and test provisioning and recovery with a
blank eMMC, failed EEPROM boot path and a connected host in both power orders.

**Owner response:**

**Resolution:**

#### RR-002-15 — Console electrical evidence gates remain open

| Locations | RPN-ICD `ICD-CON-001`, `ICD-QUAL-001`, annexes A–J, `ICD-VER-001..016/026/030`; RPN-RVP phase 6; REVIEW-001 RR-001-003/014/023/028/029/031/032/033/034 |
|---|---|
| Category | Question |
| Severity | S2 |
| Blocks | Console-side translator/power design sign-off; inherited S1 gates still block original-hardware connection |

**Remark.** The annexes give directions, rails and measurement lists but often
cited sources are secondary and do not close numeric voltage thresholds,
permitted skew, pull/rise and current limits. Saturn handshake, Dreamcast Maple
presence and electrical behaviour, PlayStation ACK/multitap and GameCube keyboard
identity have specific remaining evidence dependencies. Annex J's multiple
console supplies need a return/domain and reverse-current qualification, not an
assumption that peripherals share a supply. No measurement was provided.

**Suggested solution.** Keep inherited electrical gates; add per-annex sourced
limits with revision, or controlled fixture measurements before originals,
including partial power/shorts, switchable direction, isolation, slot timing
and neutralisation on every active port. Explicitly record the safe test sequence
for establishing unknown quantities.

**Owner response:**

**Resolution:**

#### RR-002-16 — VL805 firmware and electrical implementation lack primary evidence

| Locations | RPN-SAD `SAD-059`; RPN-ICD `ICD-HUB-001`, `ICD-REF-001`, `ICD-VER-018/019`; RPN-SRS `SRS-LIC-001` |
|---|---|
| Category | Question |
| Severity | S2 |
| Blocks | VL805 schematic, firmware procurement and provisioning sign-off |

**Remark.** VIA verifies four ports, speed modes, PCIe 2.0 and xHCI 1.0 on its
public product page. It does not substantiate the selected firmware EEPROM,
all-four-port firmware image, rail/clock sequencing, pinout or VBUS power-switch/
overcurrent interface. The Raspberry Pi 4 analogy cannot qualify a custom carrier.

**Suggested solution.** Obtain the revision-controlled VIA electrical and reference
design, confirm the standalone EEPROM image, four-port configuration and
redistribution terms, and qualify per-port current limit/OC signalling, no reverse
VBUS feed and recovery independently. Keep record of the source and revision.

**Owner response:**

**Resolution:**

#### RR-002-17 — RS-485 load is outside the named part's recommended range

| Locations | RPN-ICD `ICD-NET-001/002`, `ICD-VER-020/031`, `ICD-REF-001` R40; RPN-SAD `SAD-021/025`; TI SLOS581J Recommended Operating Conditions |
|---|---|
| Category | Correction |
| Severity | S2 |
| Blocks | Bus termination/transceiver qualification |

**Remark.** Two 100 Ω end terminations put 50 Ω on the driver before adding
bias and receiver loads. TI's ISO3088 recommended differential load starts
at 54 Ω. The ICD's claim that this part meets the specified topology is
therefore not established; nominal 0.22 V bias does not close loaded worst case.

**Suggested solution.** Reconcile terminations, actual worst-case impedance and
driver specification before selecting a part. Qualify common mode, drive swing,
edge margin, idle bias and protection at maximum installation/load.

**Owner response:**

**Resolution:**

#### RR-002-18 — Startup and AP update have no measurable boot/commit contract

| Locations | RPN-SRS `SRS-OWN-010`, `SRS-CFG-001..003`, `SRS-REL-005`, `SRS-UPD-006`, `SRS-V-012/016`; RPN-SAD `SAD-068/069`, §8, `SAD-PROTO-008` |
|---|---|
| Category | Decision |
| Severity | S2 |
| Blocks | Selecting the eMMC layout, bootloader and A/B qualification |

**Remark.** Cold boot has no owner in manual mode and must not silently restore
live controls. “Controllers reach the console within 20 s” needs an endpoint
and fixture that exclude human decision time without bypassing re-arming.
Read-only roots and “atomic commits” do not on their own specify the writable
partition/boot-metadata power-fail guarantees, trial success criterion or
rollback compatibility of migrated pairing/configuration data on 8 GB eMMC.

**Suggested solution.** Define the start-up milestone and both manual/automatic
fixtures. Give an 8 GB partition and space budget, boot retry/health/commit and
rollback rules, durable write points across the AP/NC partition of authority,
and validated retained schema or rollback on migration. Test orderly shutdown
where offered and abrupt removal at each relevant commit point, without requiring
hold-up or a shutdown command.

**Owner response:**

**Resolution:**

### Verification, input and document control

#### RR-002-19 — Several verification mappings lack an observable criterion

| Locations | RPN-SRS `SRS-V-002/004/006/007/010/012/015..018`, `SRS-LINK-002/007`, `SRS-PERF-004`, `SRS-CFG-002`, `SRS-UI-001`; RPN-ICD `ICD-VER-018/025/032/033`; RPN-HLP `HLP-V-002/003` |
|---|---|
| Category | Correction |
| Severity | S3 |
| Blocks | Signing the verification matrix |

**Remark.** V-007 names only USB gamepad/fight stick despite every supported
USB class and two load profiles; V-010 does not demonstrate all persisted
fields (automatic selection and pairings are covered unevenly elsewhere).
V-017 measures event-driven transfer start but has no test for the link
abstraction or unneeded polls. V-006 references ICD-VER-018 only by aggregate
range; HW-005's CM4 variant and touch/driver boundary lack express checks;
V-004 references rather than defines inspection of the Linux boot/login exceptions.

**Suggested solution.** Map each affected criterion explicitly and assign timing/
load fixtures to V-007/017, the host fixture to V-002/006, persistence to
V-010/015/016/018 as applicable, and part/image inspection to appropriate rows.
Retain ICD-VER-025 in V-014, ICD-VER-032 in V-017, and ICD-VER-033 in V-016;
define pass counts rather than just reporting errors in the signal test.

**Owner response:**

**Resolution:**

#### RR-002-20 — Bluetooth and kernel HID acceptance need reproducible evidence

| Locations | RPN-SAD `SAD-022/060/067`, `SAD-MAP-001/002/003`; RPN-SRS `SRS-IN-012/013/018/023/024`, `SRS-V-002/011/018`; RPN-ICD `ICD-BT-001` |
|---|---|
| Category | Question |
| Severity | S3 |
| Blocks | Freezing the supported controller corpus and Linux input image |

**Remark.** The Bluetooth rows are classes and replaceable examples, not checked-in
descriptor/report fixtures or a kernel/config/device-version inventory. “Racing
wheels need the USB path” is too broad for the transport-neutral subset. Console
coverage lists lossy substitutions but omits some output/representation limits
(six-key rollover, two simultaneous pedals on a combined axis, and which of
rumble/LED/force effects the BT reference path actually delivers).

**Suggested solution.** Keep Linux kernel HID drivers as the only device-specific
handlers. Pin and test concrete descriptor and driver paths, negative devices,
output capability by transport, and pairing/removal/reconnect/loss across service
restart and full player load. Mark untested wheel classes as unqualified, not
necessarily unsupported; preserve the bounded post-detection bus path.

**Owner response:**

**Resolution:**

#### RR-002-21 — Distribution evidence should cover the complete Linux image

| Locations | RPN-SRS `SRS-LIC-001`, `SRS-V-015`; RPN-SAD `SAD-022/055/059/060/069`; RPN-ICD `ICD-REF-001`; README Licence |
|---|---|
| Category | Enhancement |
| Severity | S3 |
| Blocks | Publishing a hub image or distributing firmware with hardware |

**Remark.** A repository-only inspection can miss components shipped in the
binary image, including kernel modules, BlueZ, userspace, Raspberry Pi wireless/
boot firmware, SWUpdate, and separately provisioned VL805 firmware.

**Suggested solution.** Add a release inventory with versions, provenance,
licences, notices, source-offer obligations where applicable and binary
redistribution permission. Apply it to the shipped image and provisioning
bundle; the docs/tools licence statement is not the licence for those binaries.

**Owner response:**

**Resolution:**

#### RR-002-22 — Feedback recovery lacks a persistent-output fence

| Locations | RPN-HLP §§6, 7.5–7.7; RPN-PS `PS-SVC-FEEDBACK`; RPN-SAD `SAD-FB-001`; RPN-SRS `SRS-OWN-011/015`, `SRS-V-008` |
|---|---|
| Category | Correction |
| Severity | S3 |
| Blocks | Enabling feedback on physical controllers through the hub link |

**Remark.** STOP is not retried and has no generation tag; the specified fallback
is effect duration. It does not explicitly define a fence on a generation or
binding change, expiry on a queued FEEDBACK, or clearing persistent outputs
such as keyboard LEDs when STOP/NOTIFY is lost and heartbeat is delayed.

**Suggested solution.** Define an AP output invalidation fence on device binding
and owner epoch/restart; reconcile it from the NC summary, bound queued event
age, and test lost STOP, swapped devices and NC/AP service restarts.

**Owner response:**

**Resolution:**

#### RR-002-23 — Specify real-time heartbeat and malformed-transfer accounting

| Locations | RPN-HLP `HLP-FRM-001/004`, `HLP-TRN-003`, `HLP-STA-003`, §§8–10; RPN-SRS `SRS-LINK-004/005`, `SRS-IN-013`, `SRS-V-017`; RPN-SAD `SAD-057/074` |
|---|---|
| Category | Correction |
| Severity | S3 |
| Blocks | Passing link fault-injection conformance |

**Remark.** Five nominal 10 ms intervals fit 50 ms from the last valid
message; a slow local clock or deferred timeout check makes a strict 50 ms
real-time test fail (50.505 ms before dispatch if −1% were allowed). AP-loss
neutralisation adds dispatch and up to the 2 ms NC-to-adapter path after
detection; it is not the physical USB detection timer (`max(50 ms, 3 report
intervals)`) and must not be used as one. Invalid sync is both uncounted and
required counted; “CRC first” cannot read a truncated frame without validating
its bounds. A truncated STATE is both required to be resent and never retried.

**Suggested solution.** Set clock/dispatch allowances or explicitly state how
nominal and real acceptance bounds relate; give the test's timestamp origin.
Separate no-message/unready, truncated, malformed, CRC-failed and old frames;
specify checks and counters in order. Resend only eligible announcements/control
messages and use the latest complete state rather than a stale STATE retransmit.

**Owner response:**

**Resolution:**

#### RR-002-24 — Register and companion metadata drift

| Locations | README Document control; RPN-RVP phases 1–2; RPN-SRS §1; RPN-SAD §11 message categories and §3; RPN-ICD §9; RPN-HLP §1 |
|---|---|
| Category | Correction |
| Severity | S4 |
| Blocks | Mechanical/document-control closure |

**Remark.** SAD §11 still cites adopted `SAD-PRP-007` as the live STATE
definition; cite HLP §7.2. ICD-HUB-001 marks the whole link P although
ICD-LINK-001 separates established electrical choices from provisional details.
The RVP literally asks for every applicable companion but engineering tables
omit README/RVP; README has no own control fields. HLP declares an F/D rule;
some normative prose, particularly the ICD's E/P/O and PS's wire prose, needs
an explicit classification convention rather than equating maturity with F/D.

**Suggested solution.** Reference adopted authorities, scope maturity flags to
the provisional details, and make README/process companion treatment and the
classification convention explicit in document control.

**Owner response:**

**Resolution:**

#### RR-002-25 — Capacity policy needs explicit treatment of indivisible hardware

| Locations | RPN-ICD `ICD-HUB-001`, `ICD-CAP-014`, Annex J; RPN-SAD `SAD-018/019/026`, `SAD-PRP-008` |
|---|---|
| Category | Question |
| Severity | S3 |
| Blocks | Signing the NC and Xbox processor resource budgets |

**Remark.** The NC uses 2/2 PL011s and each Xbox MCU uses 1/1 USB controller;
these do not have 30% spare instances. The NC SRAM amount is open, and the
preferred RP2354A's 2 MB stacked flash is not allocated across two update slots,
boot code and runtime storage. GPIO/DMA headroom does not close these budgets.

**Suggested solution.** Explicitly qualify the discrete-controller exception to
the 70% rule, provide pin mux and IRQ/DMA schedule, and size RAM and A/B flash
with a map and a worst-case load measurement before freezing the MCU variant.

**Owner response:**

**Resolution:**

## 4. Disposition table

| ID | Owner decision | Resolution | Status |
|---|---|---|---|
| RR-002-01 | | | Open |
| RR-002-02 | | | Open |
| RR-002-03 | | | Open |
| RR-002-04 | | | Open |
| RR-002-05 | | | Open |
| RR-002-06 | | | Open |
| RR-002-07 | | | Open |
| RR-002-08 | | | Open |
| RR-002-09 | | | Open |
| RR-002-10 | | | Open |
| RR-002-11 | | | Open |
| RR-002-12 | | | Open |
| RR-002-13 | | | Open |
| RR-002-14 | | | Open |
| RR-002-15 | | | Open |
| RR-002-16 | | | Open |
| RR-002-17 | | | Open |
| RR-002-18 | | | Open |
| RR-002-19 | | | Open |
| RR-002-20 | | | Open |
| RR-002-21 | | | Open |
| RR-002-22 | | | Open |
| RR-002-23 | | | Open |
| RR-002-24 | | | Open |
| RR-002-25 | | | Open |

## 5. Deferred remarks carried forward

Recovered with `git show 2d6279e^:docs/reviews/REVIEW-001.md`. All 40 remarks had
a disposition: 37 Accept, 3 Withdrawn (`008`, `009`, `012`); no formal Defer
decision in the table. “Applied – evidence pending” does not close a test gate.
The historical class-P budgets and objection to a two-port Xbox limit are not
reinstated: use the current 8 Mbit/s/under-5 m bus, four-player scope, four
Xbox emulated ports and current PS/SRS limits.

| REVIEW-001 entries | Carry-forward or superseding disposition | Owner / activity blocked |
|---|---|---|
| 001, 005, 007, 010–011, 013, 015–017, 019–020, 022, 024–026, 035–040 | Recorded decisions applied or superseded by rev 0.2/0.3. In particular SRS-UPD-005/006 replace future-only update; six-spec document set replaces the development-guide control scheme. Recheck current update before advertising it (RR-002-08/18). Historical class-P timing values in 017 superseded by current SRS/PS and targeted validation. | Project owner / applicable correction and qualification |
| 002–003, 023, 028–034 | Carry electrical and resource qualification. Annexes and A4 register exist; no result proves unpowered/high-Z, all-port timing, neutralisation, Maple or multi-console isolation. RR-002-04/15/17/25. | Project owner / original-hardware connection, Dreamcast/Saturn profile and other affected annex qualification |
| 004, 018, 021 | Current ICD-VER-018/019, ICD-VER-017/020/031 and SAD-PROTO-004/005 still need hub enumeration, timing and measured baud margins. RR-002-05/10/11/16/17. | Project owner / hub and bus conformance |
| 006 (evidence), 014, 027 | Keep commissioning/UID/entropy and source evidence gates. R1/R52–54 resolved in part; many console sources are secondary. The current USB and Bluetooth corpora replace the old two-device target, but concrete fixtures/driver evidence remain due. RR-002-15/20. | Project owner / commissioning tests, primary source qualification, input-image acceptance |
| Deferred content noted after the table (`SAD-F-001/004/005/006`) | Four ports, update, controller coverage and local UI now have normative scope. Carry their qualification (not the withdrawn IDs or suppression of these features): annex all-port tests, update/recovery before advertisement, input corpus, UI and persistence fault tests. | Project owner / respective feature release |

## 6. Checklist coverage and evidence

### Phases 1–4: inventory, consistency, trace and recomputation

1. **Baseline:** clean commit, eight inputs, control/companions, owner decisions and
   REVIEW-001 dispositions checked before any artifact was created.
2. **Mechanical:** local Markdown and image links/anchors, README table, active vs
   historical wording, numbered ID table definitions (no duplicate rows in their
   owning documents), decision/proposal/open registers, and
   normative classification reviewed. Display/adapter, AP/NC and player/port
   terminology generally separates responsibility; “hub reboot” must be read as
   NC reset in the ownership section, not as AP loss. RR-002-10/24 record exceptions.
   The checker does not claim exhaustive uniqueness/expansion of every prose ID,
   figure reference, abbreviated range or historical ID.
3. **Trace:** the changed-surface matrix below complements the SRS section 9 matrix.
   Other SRS-V entries were read for dependencies and regressions, not treated as
   executed tests. RR-002-19 records acceptance gaps.
4. **Numbers:** run `python3 docs/reviews/REVIEW-002/recompute.py` from the repository
   root. Includes independent HLP semantic encodes, PS minor-0 CRC/COBS re-encodes
   from published raw vectors, timing/clock/lease/counter, power and resource
   arithmetic. No physical timing, jitter, rail or current measured; no independent
   re-encoding of all PS payloads from prose or exhaustive offset certification
   of unchanged PS service variants. PS vectors check compatibility at framing level.

| SRS requirements | Design / interface | Verification and reviewed gap |
|---|---|---|
| SYS-013/014, HW-005, EXT-002 | SAD-004/054..056/065, AFS §7, ICD-PLAT-001/002, HLP §§1–3 | V-001/006/016; AP part check RR-002-19 |
| IN-012/013/023/024, PERF-007 | SAD-010/022/060/066/067, SAD-MAP-001/003, ICD-USB-001/BT-001, HLP §§6–7 | V-002/007/018, ICD-VER-018, HLP-V-001/002; RR-002-01/20/23 |
| LINK-001..004 | SAD-LINK-010..016, ICD-LINK-001, HLP §§3–7 | V-017, HLP-V-001/002/004, ICD-VER-032; RR-002-06/07/23 |
| LINK-005..007, PERF-001/004 | SAD-057/066/073..075/077, SAD-SCHED-001, HLP §§6–8, PS-TIMING | V-007/008/017/018, HLP-V-002/003, ICD-VER-032/033; RR-002-01/05/09 |
| REL-003..005, UI-008 | SAD-057/062/068/069, HLP §6, ICD-LINK-001/UI-001 | V-016/017, HLP-V-002/003, ICD-VER-033; RR-002-02/03/06/18 |
| UI-001/003, NET-016 | SAD-045/055/060..062/072, ICD-BT-001/UI-001, PS CAPS kind 6, HLP READ_CAPS | V-004/010/016/018; RR-002-10/13/19/20 |
| HW-007, CFG-004 | SAD-047/049/059, ICD-PWR-001/HUB-001, HLP §7.8, PS maintenance/storage | V-014/015, ICD-VER-018/019/025, HLP-V-001/003/004; RR-002-09/11/12/16 |
| CFG-002/003, HW-010, UPD-006 | SAD-027/030/048/068..070, SAD-PERSIST-001, ICD-STO-001/DBG-001/HUB-001, HLP NC_UPDATE, PS update | V-005/010/012/015/016/018, ICD-VER-023, HLP-V-001/004; RR-002-07/08/14/18/19 |

SRS-V IDs are abbreviated to V in this table. V-003 establishes ownership and
guard checks, V-009 original attachment, V-011 specialised controller modes,
and V-013 commissioning/cable/physical-enablement tests; these remain baseline
dependencies, not replacements for the changed-surface verification.

### Phase 5: protocol walkthroughs

| Scenario | Expected trace and remaining exception |
|---|---|
| Cold start and commissioning | NC BOOT_GUARD → session/roster scan → discover/assign/persist → HELLO/version → CAPS incl. kind 4 and 6 where negotiated. Separately AP/NC HELLO and AP reads authoritative network state; no persisted live controls. Bootstrap/recovery RR-002-06/14/18; kind 6 RR-002-10. |
| Configure, ARM, INPUT renew | NC validates complete routes, first ARM gives neutral, fresh INPUT renews one lease; complete snapshots, no stale INPUT retry. Repeat exact ARM with no double effect. Partial SET_ROUTES and stale AP state RR-002-01/03. |
| Revoke with ACK or lost reply | Stop old renewals, cancel old input, ACK plus drain or 110 ms from latest possible renewal, then new ARM. AP loss between steps RR-002-03; verify adapter drain gates RR-002-04/15. |
| NC reboot with live adapter; adapter reboot with live NC | Old nodes expire leases before fresh NC session. Adapter reboot inhibits, changes boot ID and needs deliberate new configuration and fresh ARM. AP must distinguish the NC's new epoch even when its HELLO arrives before loss timeout (RR-002-06). |
| Duplicate/stale/conflicting requests | PS exact duplicate caches reply, old/session/conflicting requests do not renew; HLP sequence gaps permit newer messages, but release within the HLP command ID space/epoch remains open (RR-002-06/07/23). |
| Persistent operation, lost acknowledgement | PS same transaction returns cached result; query token/progress to reconcile after ambiguous completion and never infer durability from acceptance. Across HLP retry exhaustion/restart and ownership changes, RR-002-07..09. |
| Feedback delivery, retry and expiry | PS FEEDBACK_POLL acknowledges one retained head; NC forwards/coalesces, AP applies only to the same binding, disposes on loss. Lost STOP/generation fence RR-002-22. |
| Bus faults, malformed frames, overflow, watchdog | Drop invalid frames/no stale input retry; bus loss expires adapter lease, counters expose overflow and watchdog restart uses BOOT_GUARD. Gate actual electrical and neutralisation behaviour (RR-002-04/15/17). |
| AP hang, reboot, power loss with owner armed; return | NC preserves cadence/lease, neutral on AP loss, no new owner, AP reads live state and sends fresh states without re-arming. Track partial power and restart epochs, transitions and unhealthy producers (RR-002-01..03/06/13/23). |
| UI crash while input flows | UI is a client, service manager restarts it; AP input and NC cadence remain independent. HLP UI health bit is diagnostic. Standalone service-manager restart and shared-resource isolation remain tests under V-016. |
| HLP corruption, truncation, duplicate, version mismatch, heartbeat loss | Invalid bytes never apply; gaps recover by complete updates or repair; no overlap of supported versions inhibits link; NC neutral and AP stops feedback when lost. Frame counting/retransmit, handshake and real-time timer RR-002-06/23. |
| NC_RESET misuse | Owner may still be armed during AP-side loss; stale UI state and boot GPIO are not reset authority (RR-002-02/13). |
| HLP command reply lost; IN_PROGRESS; BUSY | Retry identical ID with new sequence; 25 ms progress refreshes 50 ms timer until command bound. Cache/expiry/no-side-effect BUSY conflicted as specified (RR-002-07). |
| Management interrupted by controller state | Stop-and-wait through a per-command gate; established token can outlive loss/owner change. Admission and cleanup need a lifecycle (RR-002-09). |
| NC update over link, lost reply and no button | Stage/verify in inactive slot; without physical enable return ENABLE_REQUIRED; after ACTIVATE confirm version/slot across reset, not just cause (RR-002-08). |
| Bluetooth device loss | Device detection timing measured, unbounded by USB requirement; other players unaffected and NC-to-adapter neutralisation still bounded. Lost DEVICE and separate service health must not strand input (RR-002-01/20/23). |

### Phases 6–7: electrical and controller coverage

6. **Electrical desk review:** compared ICD §§2–5, 8–11 and annexes A–J. NES/SNES
   latch/clock and PAL pull-ups; Mega Drive/Saturn select/request/ack directions;
   N64/GameCube open-drain timing and rail use; Dreamcast Maple direction/presence/
   FRAM; PlayStation/2 open-drain data/ACK and extra multitap channel; and Xbox
   dedicated USB/power domains are present as design inputs. Checked simultaneous
   GPIO/PIO/DMA budgets and USB exceptions, isolation, shutdown/high impedance,
   protection, margin and source status; linked to the ICD qualification rows.
   Reviewed new 3.3 V link, mode 3, DATA_READY, UART and NC_RESET, power-state
   isolation, barrel protection, VL805/VBUS and display connections. Bench
   qualification and exhaustive primary confirmation of every historical console
   electrical value were **not performed**: no hardware/measurement artifacts and
   many annex values have secondary provenance; RR-002-15 retains those gates.
7. **Coverage:** compared SAD-MAP-002/003 with ICD A–J: NES/SNES/MD/Saturn digital
   layouts to pad positions, Saturn analog to sticks/triggers, N64 C/Z and GC click
   to explicit mapping, pressure for DS2/Xbox, Dreamcast fishing to axes, PlayStation
   NeGcon/Jogcon twist/dial to steering with an explicit substitution, and native
   mice/keyboards to pointer/keyboard. Wheels use independent or combined
   pedals, and map shifts/buttons separately. Storage/VMU is local; motors and
   LEDs use the supported feedback path. Verified this as model coverage, not
   every physical device: lossiness/feedback/corpus gaps RR-002-20/22.
   SAD-022 keeps generic HID first and kernel HID drivers as the only
   device-specific path; no project-specific kernel handlers authorised.

### Phase 8: current primary sources

Consulted on 2026-12-17. Downloaded/extracted the Raspberry Pi PDFs; Arm and VIA
were checked against their public manufacturer references. No VL805 confidential
datasheet or firmware was available; neither is inferred from a secondary copy.

| Source/revision consulted | Comparison and limits |
|---|---|
| R52 [Raspberry Pi CM4 RP-008168-DS](https://pip.raspberrypi.com/documents/RP-008168-DS-cm4-datasheet.pdf), Release 4, 2026-06-30; [CM4 product and SKUs](https://www.raspberrypi.com/products/compute-module-4/); [Compute Module hardware](https://www.raspberrypi.com/documentation/hardware/computemodule/rpi-cm4.md) (living docs) | Two board connectors, wireless 1 GB/8 GB configuration, Wi-Fi bands/standard, BT 5.0/BLE, selectable antenna, one USB 2.0, PCIe 2.0 x1, 2-/4-lane DSI, SPI-capable bank and 5 V supply agree. 1.4 A is typical, 4.75–5.25 V at VIN and startup sequence constrain the buck. USB recovery needs RPI_nBOOT; backup RTC, fan selection and 20 s boot are carrier/system design, not module guarantees. |
| R53 [Raspberry Pi Touch Display 2 5-inch RP-010430-MM](https://pip.raspberrypi.com/documents/RP-010430-MM-touch-display-2-5-inch-product-brief.pdf), October 2026 (publisher date 2026-10-06) | 720×1280, five-finger capacitive touch, ribbon and separate power, TFT 3.3 V/55 mA and backlight 5 V/250 mA agree. Product brief does not substitute for the carrier's DSI/control/power mapping or display isolation test. |
| R1 [Raspberry Pi RP2350 RP-008373-DS](https://datasheets.raspberrypi.com/rp2350/rp2350-datasheet.pdf), Release 9, 2026-11-19, including Apps. C/D | Checked A/B packages, stacked flash availability, processing/clock, PL011/PL022/I²C, 3×4 PIO, 16 DMA, single full-speed USB, fault-tolerant vs ADC pins and externally translated console policy, XIP/boot, OTP-provisioned UID and TRNG. UID provision is RPN policy, not a factory per-unit silicon UID guarantee. A4 identification agrees; relevant errata reviewed for GPIO leakage, USB synchronization, DMA chaining, XIP, OTP, reset and bus priority. No slave-specific SPI erratum identified in Appendix D; system timing and firmware mitigations remain to be tested. |
| R54 [Arm PL022 DDI 0194H clock ratios](https://support.arm.com/documentation/ddi0194/h/functional-overview/primecell-ssp-operation/clock-ratios) and [mode 3 framing](https://support.arm.com/documentation/ddi0194/h/functional-overview/primecell-ssp-operation/motorola-spi-format-with-spo-1--sph-1); DDI 0194G CPHA=0 framing cross-check | 12:1 slave clock limit gives 12.5 MHz at 150 MHz and 36% nominal clock margin at 8 MHz. CPHA=0 requires CS pulses between words; mode 3 permits continuous transfer. Neither proves Pico integration's first DMA byte, CS edge processing, trace margins or a worst-case 20 µs rearm. |
| [VIA Labs VL805/VL806 product page](https://www.via-labs.com/product_show.php?id=48), unversioned; R52 PCIe section | Confirms four downstream ports, xHCI, PCIe 2.0 and USB speeds. Vendor primary datasheet/reference design and the exact standalone firmware revision were **not available**. EEPROM, all-four-port firmware and VBUS electrical details remain unverified (RR-002-16). |
| R40 [TI ISO308x SLOS581J](https://www.ti.com/lit/pdf/slos581), August 2023 | ISO3088 half-duplex isolated 20 Mbit/s; recommended differential load 54–60 Ω, inconsistent with the literal topology as specified (RR-002-17). |

### Phase 9: completeness and exit

9. **Completeness:** inventoried start-up, shutdown and power loss, AP/NC persistence
   allocation, both update/recovery paths, and software/firmware distribution.
   Assessed wireless scope: Wi-Fi off, pairing authorized by a UI window, otherwise
   bonded peers only; legacy pairing inside the window is explicit owner policy,
   not an authentication guarantee. Pairing window closure on UI crash/restart,
   bond removal and radio-disabled/no-services inspection belong in the acceptance
   fixture; this review did not execute a deployed image. Reviewed mechanical
   gate, supply/environment and lab/provenance conditions. The open register
   names its blocker; the additional evidence gates are called out above rather
   than presented as reopened owner decisions.

**Not performed:** physical testing (no assembled qualification fixture or recorded
measurements); independent primary-source verification of all legacy console
parameters; proprietary VL805 electrical/firmware verification; executable
conformance or exhaustive unchanged PS schema/identifier audit (scope as stated
above). No specification edits, PDF regeneration or commit were made; owner
responses and resolutions are intentionally blank.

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

**Owner response:** Accept (project owner, 2026-12-18). The reviewer's suggested solution is approved; the Corrector applies it as directed below.
Corrector direction:
1. **Fail-neutral binding rule** (RPN-HLP `HLP-STS-003`, §7.2): a STATE entry whose binding differs from the NC's binding for that player neutralises that player instead of being ignored. The player stays neutral until a DEVICE with that binding has been received and validated against the installed routes. A lost unbind therefore fails neutral and is repaired by DEVICE.
2. **Per-player source freshness** (separate from link liveness): while a player's source is healthy, the AP sends a STATE entry for every bound player at least every 10 ms, even if the controls are unchanged. The link service emits an entry only when that device's input producer has delivered a sample or a positive health confirmation in that interval; it never repeats the last value on its own. If the NC receives no entry with the current binding for 50 ms, it sends neutral records for that player's route only. Both values reuse the `SAD-074` 10/50 ms timers, so no new constants are needed.
3. **Binding summary:** the NC sends its per-player binding summary at least every 10 ms, whatever other NC traffic is present.
4. **Failure scope:** link LOST or a peer restart neutralises all players and arms no new owner (`SAD-057`, unchanged). Per-player staleness, device loss or a binding mismatch neutralises that player only. The AP health bits stay diagnostic.
5. **Tests** (`HLP-V-002`, `SRS-V-016`): held non-neutral input with unrelated traffic continuing and (a) a stalled producer, (b) a dropped DEVICE unbind, (c) dropped STATE, (d) a swapped device. Each case shows neutral at the console path within the per-player bound plus dispatch plus the 2 ms NC-to-adapter path. Apply the real-time allowances from RR-002-23.

Rationale: reuses the decided timers and keeps `SAD-057`. An unchanged healthy device is never stale, and a wedged producer or lost DEVICE cannot keep stale controls live. RR-002-05 timing must include the periodic per-player entries.

**Resolution:** Applied 2026-12-18. RPN-HLP §7.2 (binding mismatch makes the player neutral; new HLP-STS-004 per-player freshness, 10 ms refresh only on producer evidence, 50 ms per-player neutral), §6 HLP-STA-003 (NC HEARTBEAT at least every 10 ms), §7.3 (lost DEVICE fails neutral), §7.6 (AP health bits stay diagnostic), §8 and §9 (counter 13), §10 HLP-V-002; RPN-SAD new `SAD-078`, `SAD-057` cross-reference, §10 fault table; RPN-SRS `SRS-V-016`. Evidence still needed (not a specification change): HLP-V-002 and SRS-V-016 fault tests.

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

**Owner response:** Accept (project owner, 2026-12-18). The reviewer's suggested solution is approved; the Corrector applies it as directed below.
**Owner decision (2026-12-18), option A of the options offered:** amend `SAD-075`, `HLP` §3/§8 and `ICD-LINK-001` as follows. Remove the automatic AP-initiated NC_RESET after 1 s of failed renegotiation; the NC recovers from its own faults through its hardware watchdog and BOOT_GUARD. NC_RESET remains only for an explicit UI request. That request is permitted only while the link is UP and the NC reports no owner armed in a reply received in the current link session immediately before assertion. When the NC is lost, the UI shows the fault and tells the user to power-cycle the hub. Options not chosen: keep the automatic reset; remove the NC_RESET line completely.
Corrector direction (in addition):
1. A UI-held or cached `armed=0` is never authority to reset. Any permitted assertion requires a fresh NC-reported state from the current link session.
2. The RUN driver is inactive while the AP is unpowered, in reset, booting or hung, and while its GPIO is unconfigured. Specify the default pulls and the glitch filtering or hold time in the RR-002-13 pin/power-state table.
3. Qualify AP boot defaults, power-up glitches, stale UI status, persistent link failure and a powered but hung AP; no assertion may reach RUN in these cases (`ICD-VER-033`).

**Resolution:** Applied 2026-12-18 with the owner's option A. RPN-SAD `SAD-075`; RPN-HLP §3 NC_RESET row, HLP-STA-005, §8, HLP-V-002; RPN-ICD `ICD-LINK-001` signals row and new pin/power-state table (driver off while the AP is unpowered, in reset, booting or unconfigured; default-off input pull and 5 ms filter), `ICD-VER-033`. The automatic reset after 1 s is removed everywhere (no stale wording found). Evidence still needed (not a specification change): ICD-VER-033 qualification of boot defaults, glitches, stale UI state, persistent link failure and a hung AP. Gate kept: NC_RESET stays disabled with live ownership until that evidence exists.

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

**Owner response:** Accept (project owner, 2026-12-18). The reviewer's suggested solution is approved; the Corrector applies it as directed below.
Corrector direction (RPN-SAD `SAD-057`, `SAD-OWN-001`; RPN-HLP `HLP-STA-004`):
1. **Linearisation point:** the NC's detection of AP loss. Accepted intent before that point proceeds as specified. From that point the NC starts no new transition step (no new ROUTES, ROUTES_AMEND or ARM) and suspends automatic selection.
2. **Rules per transition state at detection:**
   - (a) Intent accepted but no bus step issued: abandon it; keep the current owner, if any, armed with neutral input.
   - (b) REVOKE issued, acknowledged or not: complete it (ACK plus drain, or the 110 ms guard); the result is no owner armed. Do not ARM the new owner.
   - (c) ARM issued with an uncertain outcome: resolve it with the PS exact-retry or STATUS read within the existing retry rules. If the adapter confirms ARMED_NEUTRAL or LIVE for that generation, it is the current owner; keep it armed with neutral input. Otherwise stop renewing so its lease expires; the result is no owner.
   - (d) Partial multi-port SET_ROUTES or ROUTES_AMEND: keep each adapter's confirmed generation. Resolve any adapter with an uncertain outcome by STATUS or exact retry before it receives live input.
3. **AP return:** the NC accepts no live state or new intent until every uncertain outcome is resolved. READ_NETWORK_STATE reports the outcome, including abandoned intent (add a field or result code). The AP adopts it (`HLP-STA-002`) and never re-issues lost intent automatically.
4. **Tests:** inject AP loss at every transition step, including a lost ARM reply and partial routes (`HLP-V-002`, `SRS-V-016`).

Rationale: the NC rolls back rather than forward, so no owner is armed without an AP (literal `SAD-057`). Losing the AP mid-switch can leave no owner armed; that is safe, and the user selects again.

**Resolution:** Applied 2026-12-18. RPN-SAD new `SAD-079` and the §5 allocation paragraph; RPN-HLP HLP-STA-004 and READ_NETWORK_STATE `transition` field (largest result 128 bytes), HLP-V-002; RPN-SRS `SRS-V-016`. Evidence still needed (not a specification change): AP-loss injection at every transition step.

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

**Owner response:** Accept (project owner, 2026-12-18). The reviewer's suggested solution is approved; the Corrector applies it as directed below.
Corrector direction (RPN-ICD Annex J, `ICD-VER-016`; RPN-SRS `SRS-OWN-009/013`):
1. Withdraw the declared 500 µs. Set `neutralisation_bound_us` to the measured worst case, over all four ports, of leaf refresh timeout + queued IN-endpoint replacement + processing, rounded up with stated margin. It must not exceed 1000 µs. Until it is measured, Annex J states "to be measured, ≤ 1000 µs" and the profile is not approved. Keep the 0.2 ms refresh and 0.5 ms leaf timeout unless the measured sum exceeds 1 ms; then shorten the timeout, keeping refresh period < timeout.
2. **INPUT contract:** the gateway's bus response confirms validation and atomic installation at the gateway (accepted for forwarding) within the PS response deadline. It never claims leaf installation.
3. **Leaf forwarding:** forwarding finishes after the response. Replace the 150 µs skew and confirmation figure with a per-port forwarding deadline measured over the three serialised records plus install and confirmation, below the leaf refresh timeout. A leaf unconfirmed by that deadline neutralises its port and raises fault 2 (`SRS-IN-008`, `SAD-050`), reported in the next STATUS.
4. **REVOKE:** check with measured values that REVOKE acknowledgement after all four leaves confirm neutral fits its PS class. If it does not, use the PS drain/guard path rather than delaying the response.
5. **Tests** (extend `ICD-VER-016`): partial forwarding, all ports active, queued endpoints, late and missing leaf confirmations, and a broken internal link.

Gate: the original Xbox adapter is not connected to a console for live qualification until the bound is measured and approved.

**Resolution:** Applied 2026-12-18. RPN-ICD Annex J (installation: gateway acknowledges its own installation only, forwarding deadline to be measured, 150 µs removed; neutralisation bound "to be measured, at most 1000", 500 µs withdrawn, REVOKE acknowledgement only where it fits its deadline; resources and measurements), `ICD-VER-016`; RPN-SAD `SAD-050` and `SAD-ADAPT-001`; RPN-AFS `AFS-041` (stale 150 µs cross-reference). Evidence still needed (not a specification change): measured bound and forwarding deadline. Gate kept: the original Xbox adapter is not connected to a console for live qualification until the bound is measured and approved.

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

**Owner response:** Accept (project owner, 2026-12-18). The reviewer's suggested solution is approved; the Corrector applies it as directed below.
Corrector direction (RPN-HLP §8; RPN-SAD `SAD-073/077`):
1. **Allocations:** keep 0.3 ms normal and 0.6 ms active-management unchanged.
2. **Long-read admission:** align `SAD-077` with HLP. READ_NETWORK_STATE and other replies that do not fit the normal profile are admitted only in the active-management profile, including the automatic reads after a sequence gap or roster change. Splitting is not required: 556 µs nominal fits 0.6 ms.
3. **Overhead budget:** specify an explicit limit for AP wakeup, CS setup, inter-transfer gap and controller overhead, plus a maximum gap. Values come from measurement. If normal content plus measured overhead exceeds 0.3 ms, reduce the normal profile's maximum content (what the NC may send alongside a full STATE), not the allocation.
4. **Sample age:** measure latency from each completed sample with correlated clocks. Every entry in a transfer must meet the age bound, not only the newest.
5. **Errors and pass bound:** recover from transient errors (CRC failure, sequence gap) using the next complete STATE. The `SRS-PERF-004` end-to-end bound is passed on the measured maximum under both profiles.

Gate: no claim of the allocations until measured (`SRS-V-007/017`).

**Resolution:** Applied 2026-12-18. RPN-HLP §8 (both allocations kept; long-message admission: READ_NETWORK_STATE, NODE_SERVICE and NC_UPDATE put the link in the management profile; no splitting needed; overhead budget 24/64 µs with reduction of normal-profile content, not of the allocation; transient errors), §7.2 `ap_time_us` now the oldest entry, §7.4 READ_NETWORK_STATE, HLP-V-003; RPN-SAD `SAD-077`, `SAD-PROTO-004`; RPN-SRS `SRS-V-007`. Layout worst case restated as transfer time 276/536 µs. Evidence still needed (not a specification change): SAD-PROTO-004 gap and overhead measurement; no allocation is claimed until measured.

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

**Owner response:** Accept (project owner, 2026-12-18). The reviewer's suggested solution is approved; the Corrector applies it as directed below.
Corrector direction (RPN-HLP §§4, 6):
1. **Bootstrap:** until UP, transfers without a length announcement are fixed at HELLO size (12 + 20 = 32 bytes) in both directions.
2. **Session epoch:** add an endpoint session epoch (a random or incrementing u32) and an echo of the peer's epoch to HELLO. Keep link version 1.0, because the layouts are still a draft, and regenerate the appendix A vectors. A side reaches UP when it receives a HELLO echoing its own current epoch.
3. **Restart detection:** a HELLO received while UP with the known peer epoch is a duplicate or answer and causes no restart. A different epoch is a peer restart. This detects a quick NC reset inside 50 ms without waiting for LOST.
4. **New NC epoch:** the AP stops held feedback effects, discards its command state (`HLP-TRN-006`) and bindings, and runs READ_NETWORK_STATE and full reconciliation.
5. **New AP epoch:** the NC applies `SAD-057` (all players neutral) until reconciliation.
6. **Full reconciliation, after either reset:** the AP sends DEVICE for all players 0–3, including explicit unbound entries for absent players, then STATE. The NC neutralises any player whose binding is not re-announced.
7. **Versions:** use the highest common minor; no common major inhibits the link as now.
8. **Tests:** lost final HELLO, reordered and duplicate HELLO, a quick NC reset inside 50 ms, disjoint minor ranges.

**Resolution:** Applied 2026-12-18. RPN-HLP §7.1 HELLO gains `flags` (bit 0 up), `epoch` and `peer_epoch` (payload 20 → 28 bytes; link version stays 1.0), HLP-STA-001 (epoch handshake, restart detection without waiting for LOST), HLP-STA-002 (reconciliation after either restart, DEVICE for all four players), HLP-STA-005/007, §7.3, HLP-FRM-005, HLP-TRN-006, HLP-V-002; vectors V2 and V3 regenerated. Deviation from the response's figure: the bootstrap transfer is 40 bytes, not 32, because the approved epoch fields enlarge HELLO; the rule "fixed at HELLO size" is applied as approved. Evidence still needed (not a specification change): HLP-V-002 handshake tests.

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

**Owner response:** Accept (project owner, 2026-12-18). The reviewer's suggested solution is approved; the Corrector applies it as directed below.
Corrector direction (RPN-HLP `HLP-TRN-004..006`, §7.4):
1. **BUSY:** BUSY is not admitted, not cached and has no side effect. The AP retries the same ID within the command's completion bound.
2. **Exact-byte binding:** the NC binds its cached or in-flight ID to the exact request bytes. A repeated ID with different bytes returns a conflict result without executing.
3. **Outcomes:** define EXECUTING (IN_PROGRESS), FINAL (cached reply) and INDETERMINATE (the AP abandoned the command, or the session changed before a final reply). For an indeterminate command with a durable effect, the AP reconciles by reading durable state (READ_STATUS, network state or token query). It never replays blindly or assumes failure.
4. **ID exhaustion:** at ID 65535 the AP starts a new session (HELLO, new epoch per RR-002-06). It never wraps within a session.
5. **Deadlines:** separate the NC execution bound (§7.4) from the AP retransmission budget (3 × 50 ms). The AP abandons a command only after execution bound + retransmission budget.
6. **Exactly once:** qualify it as exactly once within one link session for a command whose final reply is cached, and at most once plus reconciliation across sessions.

**Resolution:** Applied 2026-12-18. RPN-HLP HLP-TRN-004 (BUSY not cached, resent without counting a retry; completion bound from first reception; abandon after 3 unanswered retries or completion bound + 150 ms), HLP-TRN-005, HLP-TRN-006 (exact-byte binding, MISMATCH, EXECUTING/FINAL/INDETERMINATE, reconciliation sources, ID exhaustion, exactly-once qualified), §7.4 result code 12 MISMATCH, §8, §9, HLP-V-001. Consequence recorded: a new session after ID 65535 briefly neutralises players (`SAD-057`), so the AP renews when no owner is armed unless a command is needed. Evidence still needed (not a specification change): HLP-V-001.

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

**Owner response:** Accept (project owner, 2026-12-18). The reviewer's suggested solution is approved; the Corrector applies it as directed below.
Corrector direction (RPN-HLP NC_UPDATE; RPN-SAD `SAD-070`; RPN-SRS `SRS-UPD-006`):
1. **NC-local maintenance:** entry requires no owner armed. Maintenance refuses ARM and suspends automatic selection. Exit is on completion, abort, or AP loss before ACTIVATE; on AP loss the NC discards staging.
2. **ACTIVATE ordering:** the NC first durably records the target slot, image hash/version and trial state, then sends the ACTIVATE reply, then resets after the reply has transferred.
3. **Durable outcome:** after reboot, the running slot, version and trial/confirmed/rolled-back state, plus the last activation result, are queryable in HELLO or READ_STATUS. The AP infers success only from this, never from `reset_cause`, and never re-issues ACTIVATE automatically.
4. **Physical enable:** the NC samples the enable at ACTIVATE and enforces it in its own firmware. Without it, the NC returns ENABLE_REQUIRED.
5. **Tests:** absent button, each lost reply, power cut at each step, trial rollback and confirmation.

Gate: NC update is not offered in the UI before these tests pass.

**Resolution:** Applied 2026-12-18. RPN-HLP new commands 0x33 READ_NC_UPDATE_STATE and 0x34 NC_MAINTENANCE, NC_UPDATE (physical enable sampled and enforced by the NC; durable activation record, then reply, then reset; outcome only from durable state; no automatic re-activation; NC trial confirmation), HLP-STA-007, §7.8, HLP-V-002; RPN-SAD `SAD-070`; RPN-SRS `SRS-V-012`. Evidence still needed (not a specification change): tests for no button, each lost reply, power cut at each step, rollback and confirmation. Gate kept: NC update is not offered in the UI before they pass.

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

**Owner response:** Accept (project owner, 2026-12-18). The reviewer's suggested solution is approved; the Corrector applies it as directed below.
Corrector direction (RPN-HLP §§5, 7.4, 7.8; RPN-PS §§7–8):
1. **Lifecycle:** the NC holds a lifecycle per admitted management operation: OPEN (admission checked once, token issued), STAGING or live READ, WORKING, CLOSE. Admission at OPEN, together with defined abort triggers, replaces the per-command STATE check. `NODE_SERVICE` live-READ permission covers its whole OPEN/QUERY/CLOSE envelope.
2. **Abort triggers:** an owner change involving the target adapter (REVOKE or ARM of it), or AP loss, aborts operations in STAGING or live READ. An operation in WORKING runs to completion because it cannot be interrupted safely; the NC polls its token to the final result. The NC performs abort/CLOSE and handle release by itself, without AP intent.
3. **Results:** the NC keeps each result for READ_STATUS, and the UI surfaces it. Operations on adapters not involved in the change continue.
4. **Arbitration:** automatic selection takes precedence over non-WORKING management and is not delayed by an export. It does not ARM an adapter with a WORKING persistent operation until that completes, consistent with the PS ARM precondition.
5. **Tests:** interruption in STAGING, WORKING, live READ and CLOSE by an owner change, by automatic selection and by AP loss.

Rationale: this is the simplest rule that keeps ownership timing independent of storage operations. A user-visible consequence: an export from an adapter that gains or loses ownership is aborted and can be retried.

**Resolution:** Applied 2026-12-18. RPN-HLP §7.8 management-operation lifecycle (phases, admission once at OPEN, abort triggers, NC cleanup, outcome in REPLY `detail`, arbitration with automatic selection), §7.4 NODE_SERVICE allowed column and `detail`, new HLP-V-005; RPN-SAD new `SAD-080`; RPN-SRS `SRS-V-015`. User-visible consequence recorded in SAD-080: an export from an adapter that gains or loses ownership is aborted and can be retried. Evidence still needed (not a specification change): HLP-V-005.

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

**Owner response:** Accept (project owner, 2026-12-18). The reviewer's suggested solution is approved; the Corrector applies it as directed below.
Corrector direction (RPN-PS `PS-TIMING`, CAPS, §9; RPN-SAD `SAD-013/045`):
1. **Timing class:** CAPS kind 6 moves to the existing Short class. It is 363.75 µs including request and guard and fits after the maximum INPUT. Other CAPS kinds stay Fast.
2. **Minor 0:** behaviour is unchanged, including rejection of kind 6.
3. **SAD-013:** make the 64-entry statement per kind (kind 6 allows up to 1024 entries).
4. **NOT_FOUND:** NOT_FOUND terminates a list except when the list reaches its bound. After index 1023 the NC stops without probing 1024.
5. **Vectors and tests:** add positive minor-1 boundary vectors (a 32-byte name and a full 1024-entry list) and rejection tests (kind 6 under minor 0, invalid UTF-8, duplicate keys).

**Resolution:** Applied 2026-12-18. RPN-PS §4 PS-TIMING (CAPS kind 6 in the Short class; class of a CAPS request is its kind's; cycle-budget row 31/68 bytes, 0.25/0.37 ms; fits after a timed-out maximum INPUT), §5 CAPS (a list reaching its last allowed index ends without a probe), §9 conformance tests, Appendix A two new vectors (minor-1 kind 6 index 1023 with a 32-byte name; refusal under minor 0); RPN-SAD `SAD-013`. Minor 0 unchanged; wire version stays 1.1. Review script updated for minor-1 vectors.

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

**Owner response:** Accept (project owner, 2026-12-18). The reviewer's suggested solution is approved; the Corrector applies it as directed below.
**Owner decision (2026-12-18):** relax `SRS-CFG-004`. A USB flash drive may use a free USB port only if one is available; four ports for four HID input devices take priority over USB media. No external USB hub and no fifth port are added.
- When all four ports carry input devices, USB-media operations are unavailable, and the UI says that a port must be freed.
- Split `ICD-VER-018`: four HID devices on the four ports without a drive, and a separate case with fewer HID devices plus a drive, including live export concurrent with input.
Corrector direction (in addition):
1. Keep four VL805 root ports with switched 500 mA VBUS (`SAD-059`).
2. Make `ICD-VER-018` consistent with `SRS-CFG-004`.
3. Specify the tested fixture's power, per-port overcurrent isolation, hot-plug and low/full-speed bandwidth behaviour.

**Resolution:** Applied 2026-12-18 with the owner's decision. RPN-SRS `SRS-CFG-004`; RPN-SAD `SAD-047`, `SAD-059`, §8 USB drive; RPN-ICD `ICD-PWR-001` (no external hub), `ICD-HUB-001` USB host row, `ICD-VER-018` (case 1 four HID devices, case 2 three HID devices with a drive and live export, case 3 UI message); RPN-SRS `SRS-V-002`, `SRS-V-006`. Evidence still needed (not a specification change): ICD-VER-018/019 fixture results.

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

**Owner response:** Accept (project owner, 2026-12-18). The reviewer's suggested solution is approved; the Corrector applies it as directed below.
Corrector direction (RPN-ICD `ICD-PWR-001`, `ICD-VER-025`; RPN-SAD `SAD-049`):
1. **Supply:** keep 12 V 3 A centre-positive.
2. **Input range:** specify an operating range at the hub jack of at least 12 V ±10 % (10.8–13.2 V), including cable drop.
3. **Fault envelope:** reverse polarity of the nominal supply for an unlimited duration without damage. An overvoltage of at least 20 V (commonly mis-mated barrel adapters) for an unlimited duration, with protective shutdown, no damage, and automatic recovery when a correct supply is restored.
4. **Worst-case budget:** use maximum datasheet values, not typical values: the CM4 maximum, four VBUS ports at their limit, the display, fan, NC and VL805, and NET_PWR at its 450 mA limit. Use buck efficiency at worst load and minimum input. The input must stay within 36 W with stated margin. If it does not, raise it to the owner; changing the supply is an owner decision.
5. **5 V fault containment:** a hub 5 V-rail fault must not propagate to the bus via the NET_PWR path. Specify overvoltage containment and verify it with an injected rail fault.
6. **Measurements** (extend `ICD-VER-025`): rail regulation, transients from simultaneous VBUS inrush, fan start and NET_PWR current limit, fault isolation and temperature, from minimum input through start-up and hot-plug.

**Resolution:** Applied 2026-12-18. RPN-ICD `ICD-PWR-001` (estimate marked nominal; operating range 10.8–13.2 V; fault envelope: reverse polarity and 20 V indefinitely, shutdown and automatic recovery; worst-case budget method with escalation to the owner above 36 W; 5 V fault containment for NET_PWR), `ICD-VER-025`. Evidence still needed (not a specification change): worst-case component budget and SAD-PROTO-007/ICD-VER-025 measurements before the input protection and converter are selected.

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

**Owner response:** Accept (project owner, 2026-12-18). The reviewer's suggested solution is approved; the Corrector applies it as directed below.
Corrector direction (RPN-ICD `ICD-LINK-001`, `ICD-UI-001`, `ICD-VER-032/033`):
1. **Pin/power-state table:** add a table for every hub-link signal (SCK, MOSI, MISO, CS, DATA_READY, NC_RESET, UART TX/RX). For each, give: voltage domain, permitted driver, idle pull owner and value, reset and boot defaults, leakage and back-power path with limits, and clamp/series elements. Cover the states both powered, AP off/NC on, AP on/NC off, either in reset or boot, and AP hung. MISO is high-impedance whenever CS is deasserted.
2. **Bidirectional test:** extend `ICD-VER-033` to both partial-power directions, floating inputs, and UART logging while either side is down.
3. **Display:** specify the CM4 DSI connector and lane count, touch I²C and control signals, CM4 pins, device-tree overlay and cable, all as required by R53 and the current Raspberry Pi documentation (not assumed). Supply the display from a switched, current-limited branch. Use a touch/control bus not shared with any function in the input path.
4. **Display fault test:** a shorted or disconnected display does not interrupt input.

**Resolution:** Applied 2026-12-18. RPN-ICD `ICD-LINK-001` (power-states row and new pin/power-state table for CS, SCK, MOSI, MISO, DATA_READY, NC_RESET, UART TX/RX), `ICD-UI-001` (DSI port, lanes, touch I²C and control per R53 recorded in the schematic; switched, current-limited display branch; touch bus not shared with the input path), `ICD-VER-033` (both directions, floating inputs, UART), new `ICD-VER-035` (display isolation); RPN-SRS `SRS-V-016`. Resistor values remain P for the schematic. Evidence still needed (not a specification change): ICD-VER-033/035.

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

**Owner response:** Accept (project owner, 2026-12-18). The reviewer's suggested solution is approved; the Corrector applies it as directed below.
Corrector direction (RPN-ICD `ICD-HUB-001`; RPN-SAD `SAD-059/069/076`). Choice: **hardware sequencing, with no new user control.**
1. **USB-boot selection:** when a host is connected to the service port, its VBUS pulls `RPI_nBOOT` low through a simple hardware stage, within 2 ms of the hub's +5 V rising. The CM4 then enters USB boot. With no host connected, the CM4 boots normally from eMMC. This works without Linux, keeps the recovery button's meaning, and keeps the decided "touchscreen and recovery button only" control set. Consequence: a host connected at power-up always enters USB boot; document this in the service procedure.
2. **USB-C role:** device role (UFP) only, with Rd on CC1/CC2. The hub never sources VBUS on this port. Host VBUS is used only for sensing, through a high-impedance path. No back-feed is permitted between host VBUS and the hub 5 V rail in either direction.
3. **Tests:** blank eMMC, failed EEPROM boot path, host connected before and after hub power, and host connected while running (no reset or change of boot).

Fallback: if the 2 ms sequencing cannot be qualified, the Corrector raises an internal service jumper as an owner decision. It does not add an external control.

**Resolution:** Applied 2026-12-18. RPN-ICD `ICD-HUB-001` service-port row (UFP-only USB-C with Rd, no VBUS sourcing; host VBUS pulls RPI_nBOOT low within 2 ms; no back-feed; fallback internal jumper raised to the owner), `ICD-PLAT-002`, new `ICD-VER-034`; RPN-SAD `SAD-069`; RPN-SRS `SRS-HW-010`, `SRS-V-012`. Evidence still needed (not a specification change): ICD-VER-034 qualification of the 2 ms sequencing; the circuit is P.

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

**Owner response:** Accept (project owner, 2026-12-18). The reviewer's suggested solution is approved; the Corrector applies it as directed below.
Corrector direction (RPN-ICD `ICD-CON-001`, `ICD-QUAL-001`, annexes A–J):
1. **Inherited gates:** keep every inherited electrical gate (REVIEW-001 RR-001-003/014/023/028/029/031..034).
2. **Per-annex limits table:** give each numeric limit (thresholds, abs-max, skew, pull/rise, current) with a primary source, revision and retrieval date, or mark it "to be measured" with its fixture method. Secondary sources remain leads only.
3. **Safe test sequence** (record in `ICD-QUAL-001`):
   1. Passive high-impedance characterisation of the console port, with nothing driving.
   2. The adapter against a fixture or console simulator, including partial power, shorts and direction switching.
   3. Current-limited connection to original hardware with the adapter's outputs high-impedance.
   4. Driven tests, including slot timing and neutralisation on every active port.
4. **Named evidence items:** Saturn handshake, Dreamcast Maple presence and electrical behaviour, PlayStation ACK/multitap, and GameCube keyboard identity.
5. **Annex J:** qualify return paths, domains and reverse current for multiple console supplies. Do not assume a shared supply.

Gate: no original-hardware connection before the applicable gates pass.

**Resolution:** Applied 2026-12-18 as a specification rule; the per-annex data cannot be applied. RPN-ICD `ICD-CON-001` new Limits field (source, revision, date and flag, or "to be measured" with fixture and method), `ICD-QUAL-001` safe test sequence and named evidence items (Saturn handshake, Maple presence and electrical behaviour, PlayStation ACK and multitap, GameCube keyboard identity, Xbox supply domains), Annex J supply domains. Not applied: populating each annex's limits table with primary sources, because those sources and measurements are not available; this remains evidence. Gates kept: every inherited REVIEW-001 electrical gate; no original-hardware connection before the applicable gates pass.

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

**Owner response:** Accept (project owner, 2026-12-18). The reviewer's suggested solution is approved; the Corrector applies it as directed below.
Corrector direction (RPN-SAD `SAD-059`; RPN-ICD `ICD-HUB-001`, `ICD-REF-001`):
1. **Primary evidence:** obtain VIA's revision-controlled electrical datasheet and reference design, under NDA if required. Confirm the standalone EEPROM image, the four-port configuration and the redistribution terms. Record source and revision in `ICD-REF-001`.
2. **SAD-059 status:** mark the VL805 "selected, pending primary evidence"; schematic and firmware procurement stay blocked until then. If the evidence or redistribution terms cannot be obtained, raise it to the owner, because controller selection is an owner decision.
3. **Qualification:** per-port current limit and overcurrent signalling, no reverse VBUS feed, and recovery.

**Resolution:** Applied 2026-12-18. RPN-SAD `SAD-059` (VL805 selected pending primary evidence; selection returns to the owner if evidence or terms are unavailable); RPN-ICD `ICD-HUB-001` USB host row, `ICD-VER-019` (no reverse VBUS, recovery), new source R55 (unversioned product page). Not applicable in this cycle: VIA's datasheet, reference design, EEPROM image and redistribution terms were not obtained. Gate kept: VL805 schematic, firmware procurement and provisioning sign-off.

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

**Owner response:** Accept (project owner, 2026-12-18). The reviewer's suggested solution is approved; the Corrector applies it as directed below.
Corrector direction (RPN-ICD `ICD-NET-001/002`, `ICD-VER-020/031`, `ICD-REF-001` R40):
1. **Withdraw the claim** that ISO3088 meets the specified topology.
2. **Worst-case load:** compute the differential load from both terminations at tolerance, the bias network, and the maximum unit loads (hub plus 10 adapters).
3. **Termination and transceiver:** choose them so the worst-case load is within the transceiver's specified range, as close as practical to the 100 Ω ±15 % cable.
   - Preferred path: keep an ISO3088-class part and raise the terminations (for example to 120 Ω), if signal-integrity measurement at 8 Mbit/s on the maximum trunk shows positive edge and sampling margin.
   - Otherwise: select a transceiver specified for the lower load.
4. **Requalify:** idle bias (≥ 0.2 V), drive swing (≥ 1.5 V), common mode, edge margin and protection at maximum installation, with the `ICD-VER-020/031` thresholds unchanged.

Gate: bus termination/transceiver qualification stays blocked until this is done.

**Resolution:** Applied 2026-12-18. RPN-ICD `ICD-NET-001` termination row (value chosen with the transceiver for the worst-case load; 2 × 100 Ω not used; preferred path and alternative), bias row, transceiver row (ISO3088 compliance claim withdrawn), `ICD-VER-031`. Evidence still needed (not a specification change): worst-case load calculation and ICD-VER-020/031 measurements. Gate kept: bus termination and transceiver qualification.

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

**Owner response:** Accept (project owner, 2026-12-18). The reviewer's suggested solution is approved; the Corrector applies it as directed below.
Corrector direction (RPN-SRS `SRS-REL-005`, `SRS-OWN-010`; RPN-SAD `SAD-069`):
1. **Start-up milestone:** from power-on until the first controller state from an attached controller is present at the adapter's console connector. The 20 s requirement is kept.
   - Automatic fixture: automatic selection enabled, console on and active, controllers attached or bonded before power-on.
   - Manual fixture: identical, except owner selection is injected at the instant the UI first accepts input. This excludes human decision time but not arming.
   - Cold boot never restores live controls without arming.
2. **Initial 8 GB layout budget:** boot A/B 256 MiB each, root A/B 2 GiB each, data 1 GiB, update staging 2 GiB, remainder reserve. The Corrector adjusts sizes to measured image sizes and records them.
3. **Trial boot:** a new image boots as a trial using the Raspberry Pi firmware's A/B trial-boot mechanism or a boot counter. Either must be qualified, not assumed.
4. **Commit and rollback:** commit only when the milestone is reached and the link, input and UI services stay healthy for a defined period, which the Corrector sets. A watchdog reset or power loss during the trial boots the previous slot.
5. **Durable write points:** a journaling data partition. Each write is temp, fsync, rename, then directory fsync. NC-authoritative data (roster, automatic selection) is written only on the NC (`SAD-068`).
6. **Schema migration:** each schema is versioned. Migration writes a new-version copy and keeps the old one until commit; rollback uses the old copy. Document that changes made during a failed trial are lost on rollback.
7. **Tests:** abrupt power removal at every commit point (staging, trial boot, commit, configuration write, migration), and orderly shutdown where offered. No hold-up and no shutdown command are required.

**Resolution:** Applied 2026-12-18. RPN-SAD §8 new "Application-processor start-up, update and commit" (milestone and both fixtures, initial 8 GB layout, trial boot and commit, durable writes, schema migration, power-fail points), `SAD-069`, `SAD-PROTO-008`; RPN-SRS `SRS-REL-005`, `SRS-V-012`, `SRS-V-016`. Evidence still needed (not a specification change): trial-boot mechanism qualification and SAD-PROTO-008 measurements; partition sizes are an initial budget to be adjusted to measured images.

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

**Owner response:** Accept (project owner, 2026-12-18). The reviewer's suggested solution is approved; the Corrector applies it as directed below.
Corrector direction (RPN-SRS §9; RPN-ICD `ICD-VER-*`; RPN-HLP `HLP-V-*`). Map every criterion explicitly:
- **V-007:** every supported USB input class, under both load profiles.
- **V-017:** a test of the link abstraction, and a criterion of no transfer without cause over a measured window.
- **V-002/006:** the host fixture. V-006 lists the `ICD-VER-018` cases individually.
- **Persisted fields:** every persisted field (including automatic selection and pairings) is assigned to V-010, V-015, V-016 or V-018 as applicable.
- **Inspection rows:** add rows for the HW-005 CM4 variant and the touch/driver boundary.
- **V-004:** define the inspection of the Linux boot/login exceptions.
- **Retained mappings:** `ICD-VER-025` in V-014, `ICD-VER-032` in V-017, `ICD-VER-033` in V-016.
- **Signal test:** define pass counts (zero errors over a stated number of transfers).

**Resolution:** Applied 2026-12-18. RPN-SRS `SRS-V-002` (host fixture, BT fixtures), `SRS-V-004` (Linux image inspection defined), `SRS-V-006` (ICD-VER-018 cases, ICD-VER-019, CM4 variant and touch/driver inspection), `SRS-V-007` (every USB class, both profiles), `SRS-V-008`, `SRS-V-010` (every SRS-CFG-002 field), `SRS-V-012`, `SRS-V-015`, `SRS-V-016`, `SRS-V-017` (no transfer without cause; link abstraction), `SRS-V-018`; ICD-VER-025 kept in V-014, ICD-VER-032 in V-017, ICD-VER-033 in V-016; RPN-ICD `ICD-VER-032` pass count (zero failures over at least 600,000 transfers).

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

**Owner response:** Accept (project owner, 2026-12-18). The reviewer's suggested solution is approved; the Corrector applies it as directed below.
Corrector direction (RPN-SAD `SAD-022/060/067`, `SAD-MAP-*`; RPN-SRS `SRS-V-002/011/018`):
1. **Device-specific handlers:** keep Linux kernel HID drivers as the only device-specific handlers.
2. **Fixtures and inventory:** check in a descriptor/report fixture for each corpus device. Add an inventory of kernel version, configuration, drivers and device firmware versions. Include negative devices.
3. **Output capability:** add a per-transport table of which rumble, LED and force effects are delivered, Bluetooth reference path included.
4. **Representation limits:** document six-key rollover and two pedals on a combined axis.
5. **Wheel wording:** replace "racing wheels need the USB path" with "wheel classes not tested on a transport are unqualified on it".
6. **Tests:** pairing, removal, reconnect and loss across BlueZ/input service restart and at full player load, preserving the bounded post-detection bus path.

**Resolution:** Applied 2026-12-18. RPN-SAD `SAD-MAP-001` (wheel wording: untested classes unqualified on a transport, not unsupported; checked-in fixtures and kernel/driver/firmware inventory; negative devices; output capability by transport), `SAD-MAP-003` (representation limits: six-key rollover, combined pedal axis, clutch, feedback by device and transport); RPN-SRS `SRS-V-002`, `SRS-V-018`. Kernel HID drivers remain the only device-specific handlers. Evidence still needed (not a specification change): fixtures and the inventory themselves.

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

**Owner response:** Accept (project owner, 2026-12-18). The reviewer's suggested solution is approved; the Corrector applies it as directed below.
Corrector direction (RPN-SRS `SRS-LIC-001`, `SRS-V-015`; README Licence):
1. **Release inventory:** require one for each shipped hub image and provisioning bundle. It lists component, version, provenance, licence, notices, any source-offer obligation and binary redistribution permission. It covers the kernel and modules, BlueZ, userspace, Raspberry Pi boot and wireless firmware, SWUpdate and the VL805 firmware.
2. **README:** state that the repository licence covers the docs and tools only.

Gate: no image is published until its inventory is complete. VL805 firmware redistribution depends on RR-002-16.

**Resolution:** Applied 2026-12-18. RPN-SRS `SRS-LIC-001` (release inventory for each distributed image, bundle and firmware release), `SRS-V-015` (inventory inspection); README Licence (repository licence covers documentation and tools only). Gate kept: no hub image is published until its inventory is complete; VL805 firmware redistribution depends on RR-002-16.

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

**Owner response:** Accept (project owner, 2026-12-18). The reviewer's suggested solution is approved; the Corrector applies it as directed below.
Corrector direction (RPN-HLP §§6, 7.5–7.7; RPN-SAD `SAD-FB-001`):
1. **Output fence:** the AP tags each feedback effect and persistent output with (player binding, NC epoch per RR-002-06, owner generation). On any change it stops the affected effects and restores persistent outputs, such as keyboard LEDs, to their default.
2. **Reconciliation:** the AP reconciles the fence from the NC binding/state summary.
3. **Queued events:** the AP discards a queued FEEDBACK older than a stated bound, no greater than the effect's maximum duration.
4. **STOP:** STOP stays unretried. The fence plus bounded effect duration are the recovery.
5. **Tests:** lost STOP, swapped devices, NC restart and AP service restart.

**Resolution:** Applied 2026-12-18. RPN-HLP §7.7 (event older than its duration discarded at the NC or AP; FEEDBACK_STOP unretried; output fence on binding, NC epoch and generation, checked on every NC HEARTBEAT, lock LEDs restored), HLP-STA-002/005, §9 counter 9, HLP-V-001; RPN-SAD §7; RPN-SRS `SRS-V-008`. Evidence still needed (not a specification change): HLP-V-001 and SRS-V-008 tests.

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

**Owner response:** Accept (project owner, 2026-12-18). The reviewer's suggested solution is approved; the Corrector applies it as directed below.
Corrector direction (RPN-HLP §§4, 6, 8–10; RPN-SRS `SRS-LINK-004/005`):
1. **Real-time loss acceptance:** keep 10/50 ms nominal. Loss is declared no earlier than 50 ms and no later than 50 ms + specified clock tolerance + timer-check granularity (≤ 1 ms).
2. **Timestamp origin:** the end of the last valid message on the wire (CS deassertion).
3. **AP-loss neutralisation acceptance:** that bound + dispatch + the 2 ms NC-to-adapter path. It is not the USB detection timer, and must not be used as one.
4. **Frame classification order:** no message or not ready (uncounted); length/bounds check; truncated; malformed sync or header; CRC failed; old or duplicate sequence. Each class after the first has its own counter.
5. **Retransmission:** STATE is never retransmitted; the next complete current STATE is used. Only eligible announcements and control messages are resent. Remove the contradictory sentences.

**Resolution:** Applied 2026-12-18. RPN-HLP HLP-FRM-001 (classification order with one counter each), message-format sync row, HLP-FRM-004 (cut-short STATE/HEARTBEAT replaced with current content and the same sequence number; others resent), HLP-STA-003 (real-time loss 50–51.5 ms from CS deassertion), HLP-STA-004 (AP-loss neutral at the adapter within 53.5 ms, distinct from USB detection), §8, §9 (counters 11 and 12; READ_LINK_DIAGNOSTICS 56 bytes), HLP-V-001/002. Review script updated. Evidence still needed (not a specification change): HLP-V-001/002.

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

**Owner response:** Accept (project owner, 2026-12-18). The reviewer's suggested solution is approved; the Corrector applies it as directed below.
Corrector direction:
1. **SAD §11:** cite HLP §7.2 for STATE instead of `SAD-PRP-007`.
2. **ICD-HUB-001:** scope the maturity flags: E for the established electrical choices, P only for the provisional details named in `ICD-LINK-001`.
3. **Companion treatment:** RVP phase 2 states that engineering specifications list the other five specifications, and that README lists all six plus RVP. README states it has no own revision and follows the set.
4. **Classification:** each specification states its F/D classification rule for `shall` statements, separately from maturity flags (E/P/O). ICD and PS need an explicit statement.

**Resolution:** Applied 2026-12-18. RPN-SAD §11 Controller state row cites RPN-HLP §7.2; RPN-ICD `ICD-HUB-001` hub-link rows E with provisional details P, flag scope stated, classification paragraph; RPN-PS §1 classification paragraph (D); RPN-RVP Phase 2 companion-list row and date; README Document control (no own revision; companion and classification convention).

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

**Owner response:** Accept (project owner, 2026-12-18). The reviewer's suggested solution is approved; the Corrector applies it as directed below.
Corrector direction (RPN-SAD `SAD-018/019/026`, `SAD-PRP-008`; RPN-ICD `ICD-HUB-001`, Annex J):
1. **70 % rule:** it applies to divisible resources (GPIO, DMA, PIO state machines, SRAM, flash, CPU time). An indivisible controller instance (PL011, USB controller) may be fully allocated when its allocation is fixed by design; record it as a named exception per instance.
2. **Allocation detail:** provide the NC and Xbox pin mux and the IRQ/DMA schedule.
3. **Memory maps:** an SRAM map, and a flash map for the RP2354A 2 MB covering boot, NC slots A/B, configuration store and runtime storage.
4. **Measurement:** measure worst-case load before freezing the MCU variant. If flash or RAM cannot meet 70 %, select a larger RP2350-family variant or external flash.

**Resolution:** Applied 2026-12-18. RPN-SAD `SAD-026` (70 % rule for divisible resources; named exceptions for indivisible instances), `SAD-PRP-008` (SRAM and flash maps, pin mux, IRQ/DMA schedule, measurement before freezing the variant); RPN-ICD `ICD-CON-001` Resources field, `ICD-HUB-001` resource table (UART 2/2 exception, flash row, freeze conditions), Annex J resources (USB 1/1 exception). Evidence still needed (not a specification change): SRAM and flash maps, pin mux, IRQ/DMA schedule and worst-case load measurement. Gate kept: signing the NC and Xbox resource budgets.

## 4. Disposition table

| ID | Owner decision | Resolution | Status |
|---|---|---|---|
| RR-002-01 | Accept (2026-12-18) | HLP §§6–10; SAD-078, SAD-057, SAD §10; SRS-V-016 | Applied – awaiting re-review; evidence gate open |
| RR-002-02 | Accept (2026-12-18) | SAD-075; HLP §3, §6, §8, §10; ICD-LINK-001, ICD-VER-033 | Applied – awaiting re-review; evidence gate open |
| RR-002-03 | Accept (2026-12-18) | SAD-079, SAD §5; HLP §6, §7.4, §10; SRS-V-016 | Applied – awaiting re-review; evidence gate open |
| RR-002-04 | Accept (2026-12-18) | ICD Annex J, ICD-VER-016; SAD-050, SAD-ADAPT-001; AFS-041 | Applied – awaiting re-review; evidence gate open |
| RR-002-05 | Accept (2026-12-18) | HLP §7.2, §7.4, §8, §10; SAD-077, SAD-PROTO-004; SRS-V-007 | Applied – awaiting re-review; evidence gate open |
| RR-002-06 | Accept (2026-12-18) | HLP §4, §5, §6, §7.1, §7.3, §10, App. A V2/V3 | Applied – awaiting re-review; evidence gate open |
| RR-002-07 | Accept (2026-12-18) | HLP §5, §7.4, §8, §9, §10 | Applied – awaiting re-review; evidence gate open |
| RR-002-08 | Accept (2026-12-18) | HLP §6, §7.4, §7.8, §10; SAD-070; SRS-V-012 | Applied – awaiting re-review; evidence gate open |
| RR-002-09 | Accept (2026-12-18) | HLP §7.4, §7.8, §10; SAD-080; SRS-V-015 | Applied – awaiting re-review; evidence gate open |
| RR-002-10 | Accept (2026-12-18) | PS §4, §5, §9, App. A; SAD-013 | Applied – awaiting re-review |
| RR-002-11 | Accept (2026-12-18) | SRS-CFG-004; SAD-047, SAD-059, SAD §8; ICD-PWR-001, ICD-HUB-001, ICD-VER-018 | Applied – awaiting re-review; evidence gate open |
| RR-002-12 | Accept (2026-12-18) | ICD-PWR-001, ICD-VER-025 | Applied – awaiting re-review; evidence gate open |
| RR-002-13 | Accept (2026-12-18) | ICD-LINK-001, ICD-UI-001, ICD-VER-033, ICD-VER-035; SRS-V-016 | Applied – awaiting re-review; evidence gate open |
| RR-002-14 | Accept (2026-12-18) | ICD-HUB-001, ICD-PLAT-002, ICD-VER-034; SAD-069; SRS-HW-010, SRS-V-012 | Applied – awaiting re-review; evidence gate open |
| RR-002-15 | Accept (2026-12-18) | ICD-CON-001, ICD-QUAL-001, Annex J (rule); per-annex limits not populated | Partly applied – awaiting re-review; evidence gate open |
| RR-002-16 | Accept (2026-12-18) | SAD-059; ICD-HUB-001, ICD-VER-019, ICD-REF-001 R55 | Partly applied – awaiting re-review; evidence gate open |
| RR-002-17 | Accept (2026-12-18) | ICD-NET-001, ICD-VER-031 | Applied – awaiting re-review; evidence gate open |
| RR-002-18 | Accept (2026-12-18) | SAD §8, SAD-069, SAD-PROTO-008; SRS-REL-005, SRS-V-012, SRS-V-016 | Applied – awaiting re-review; evidence gate open |
| RR-002-19 | Accept (2026-12-18) | SRS §9 V-002/004/006/007/008/010/012/015–018; ICD-VER-032 | Applied – awaiting re-review |
| RR-002-20 | Accept (2026-12-18) | SAD-MAP-001, SAD-MAP-003; SRS-V-002, SRS-V-018 | Applied – awaiting re-review; evidence gate open |
| RR-002-21 | Accept (2026-12-18) | SRS-LIC-001, SRS-V-015; README Licence | Applied – awaiting re-review; evidence gate open |
| RR-002-22 | Accept (2026-12-18) | HLP §6, §7.7, §9, §10; SAD §7; SRS-V-008 | Applied – awaiting re-review; evidence gate open |
| RR-002-23 | Accept (2026-12-18) | HLP §4, §6, §7.4, §8, §9, §10 | Applied – awaiting re-review; evidence gate open |
| RR-002-24 | Accept (2026-12-18) | SAD §11; ICD intro, ICD-HUB-001; PS §1; RVP §4 Phase 2; README | Applied – awaiting re-review |
| RR-002-25 | Accept (2026-12-18) | SAD-026, SAD-PRP-008; ICD-CON-001, ICD-HUB-001, Annex J | Applied – awaiting re-review; evidence gate open |

**Correction cycle, 2026-12-18 (RPN-RVP section 8).** All 25 accepted responses were
applied to their authoritative documents: RPN-SRS, RPN-ICD, RPN-SAD, RPN-PS, RPN-HLP and
RPN-AFS (`AFS-041`, a stale cross-reference of RR-002-04), the README and RPN-RVP. Each
amended document has a new dated change-history row; no revision or status was changed.
New identifiers: `SAD-078..080`, `HLP-STS-004`, `HLP-V-005`, `ICD-VER-034..035`, R55,
HLP result code 12 and commands 0x33/0x34, HLP counters 11..13. No identifier was
reused or withdrawn. Not applicable in this cycle, with the reason: RR-002-15's per-annex
limits from primary sources and RR-002-16's VIA documents, because the evidence is not
available; their rules and gates are in place. After the edits, `check_links.py` (82
targets, 0 failures) and `recompute.py` passed. `recompute.py` was updated for the
changed expected results: 28-byte HELLO with regenerated V2/V3, transfer time 276/536 µs
and overhead budget 24/64 µs, READ_NETWORK_STATE reply 146 bytes, READ_LINK_DIAGNOSTICS
74 bytes, CAPS kind 6 in the Short class, and two minor-1 PS vectors. The PDFs were
regenerated with `tools/pdf/build-pdf.sh`. Nothing was committed. "Applied" means the
specification text changed. Closure, and every qualification test named in a Resolution,
remain open for the RPN-RVP section 9 re-review.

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

## 7. Post-correction re-review addendum — 2026-12-18

| Field | Record |
|---|---|
| Role | Reviewer under RPN-RVP §9; not Corrector |
| Original reviewed baseline | `955d7e65ffda9cd897364361379994c139831dd0` |
| Corrected baseline | `da21da418457ebe6954750e2b8bd7ef36246003a`; `git status --porcelain=v1 --untracked-files=all` was empty at entry |
| Comparison | `git diff 955d7e65..da21da4`: README, six specifications and RVP changed; seven PDF binaries changed in the correction commit and were not regenerated or requalified here. `39a57af` records the original review and fixtures. |
| Disposition inputs | All 25 Owner Accept responses dated 2026-12-18, the corresponding resolutions and the REVIEW-001 carry-forward in §5 above |
| Scope | Full Phase 2 and Phase 4 desk checks; changed areas and dependencies only in Phases 5–9. No new full traceability phase, executable implementation conformance, hardware tests, measurements, or destructive tests. |
| Result | **Does not meet exit criteria.** Desk results are not qualification results. |

### 7.1 Closure and evidence by original remark

**Verified** means the accepted specification correction is present and coherent in the
checked scope; it does not mean the implementation passed. **Incomplete** means there
is a missing part or an unresolved edge. **Contradicted** means the corrected text or
a binding dependency permits or requires a conflicting result. An open gate below is
owned by the project owner pending assignment of the qualification work; none was run.
Where a remark has no independent evidence gate, broader conformance still applies.

| Remark | Specification assessment | Evidence status and blocked activity |
|---|---|---|
| RR-002-01 **S1** | **Incomplete.** HLP §§6–7 and SAD-078 separate link liveness from validated player binding and producer freshness; NC heartbeat carries bindings regardless of traffic. The acceptance timer lacks the real-time allowance and a common start/dispatch definition (RR-002-28/37). | **Open:** HLP-V-002/SRS-V-016, held input with stalled producer, missing unbind/STATE and swap while other traffic and players continue. Blocks armed play through HLP. |
| RR-002-02 **S1** | **Contradicted.** Automatic reset is gone; HLP §3 requires a current-session UI-triggered NO_OWNER read. Its 100 ms authorization window and AP-only driver do not enforce the accepted live-ownership/hung-AP exclusion (RR-002-26). | **Open:** ICD-VER-033 and HLP-V-002, including automatic arm racing the read, hung output, boot/reset/unpowered GPIO, glitches, stale UI and persistent link failure. Blocks enabling NC_RESET where ownership can be live. |
| RR-002-03 **S1** | **Incomplete.** SAD-079 covers the four loss cases, freezes new steps, and gates live input until reconciliation. HLP reports a transition byte, but consume-on-read loses the outcome if the reply is lost across sessions; no explicit pending outcome for an AP that returns while the NC is resolving it (RR-002-28). | **Open:** HLP-V-002/SRS-V-016, AP loss at each manual/automatic transition and each amendment; lost ARM/REVOKE replies, both guard paths and return during recovery. Blocks operational route changes, automatic selection and owner switches. |
| RR-002-04 **S1** | **Contradicted.** Annex J, SAD-050 and AFS-041 withdraw 500/150 µs claims, require measured forwarding and keep the 1 ms ceiling. PS still promises installation before INPUT OK and inhibition before REVOKE OK, while Annex J permits early OK (RR-002-27). | **Open:** ICD-VER-016 plus Annex J deadline, skew, all-port refresh and reverse-current measurements. Blocks connecting the Xbox adapter to an original console for live qualification. |
| RR-002-05 | **Contradicted.** HLP §8 has both profiles, long-command admission and oldest-entry timestamps; 276/536 µs are correct for the named transfer pairs, not the normal worst case (RR-002-29). | **Open:** HLP-V-003, SAD-PROTO-004/005, SRS-V-007; per-entry aged samples with correlated clocks, both profiles, loaded SPI/DMA and unchanged bus cadence. Blocks scheduling freeze and allocation claims. |
| RR-002-06 | **Incomplete.** 28-byte HELLO, 40-byte bootstrap (accepted rule is HELLO-sized, not the superseded 32-byte figure), epoch echo, disjoint-minor handling and all-four DEVICE reconciliation are present. Sequence bootstrap and stale/one-sided restart handling are not unambiguous (RR-002-30). | **Open:** HLP-V-002, independent endpoint restarts, reordered/duplicate HELLO, lost final HELLO, immediate reset and disjoint versions. Blocks interoperable restart/negotiation implementation. |
| RR-002-07 | **Contradicted.** HLP separates BUSY, IN_PROGRESS and INDETERMINATE and forbids ID wrap, but early abandon contradicts the Owner's execution-plus-retransmission rule; argument-only matching and cache replacement leave wrong-command/stale-ID cases (RR-002-31). | **Open:** HLP-V-001, identical/conflicting retries, stale IDs, deadline and durable reconciliation across exhaustion/restarts. Blocks retry and persistent-command clients. |
| RR-002-08 | **Incomplete.** HLP 0x30/33/34, SAD-070 and V-012 add NC-enforced enable, maintenance, durable activation and rollback. Query lacks unambiguous activation identity, and reset sequencing does not cover all failed delivery paths (RR-002-32). | **Open:** HLP-V-002/SRS-V-012, physical enable refusal, lost/truncated replies, power cuts, confirmation/rollback. Blocks advertising or enabling NC update in the UI. |
| RR-002-09 | **Incomplete.** HLP §7.8/SAD-080 define admission, cleanup and outcomes, but not a safe bounded cleanup for a WORKING live snapshot or a lost OPEN reply with an unknown PS token (RR-002-33). | **Open:** HLP-V-005/SRS-V-015, owner change/AP loss at every phase, including missing token and link/node reset. Blocks concurrent live export, automatic selection and maintenance. |
| RR-002-10 | **Verified.** PS §§4–5/9 and SAD-013 put kind 6 in Short, stop at index 1023, and keep minor-0 refusal. Updated vectors and timing verified; inherited kind-0 issue is separate (RR-002-38). | No independent pending gate named in the resolution. PS 1.1 executable parser/scheduler conformance under SRS-V-004 is **open** for implementation acceptance. |
| RR-002-11 | **Verified.** SRS-CFG-004, SAD-047/059 and ICD specify four input-priority ports, drive only on a free port, no external hub, and the three fixture/UI cases. | **Open:** ICD-VER-018/019; blocks USB topology/fixture sign-off. VL805 procurement/schematic remains separately gated by RR-002-16. |
| RR-002-12 | **Contradicted.** ICD-PWR-001 marks 73% nominal and adds range/fault budgeting; the new 36 W rule fails to enforce 3 A at 10.8 V and its test does not match allowed safe shutdown or indefinite exposure (RR-002-34). | **Open:** component worst-case budget, SAD-PROTO-007/ICD-VER-025 low-line, inrush, thermal, fault and recovery evidence. Blocks input protection/converter selection and qualification. |
| RR-002-13 | **Incomplete.** ICD-LINK-001 and ICD-UI-001 now enumerate both-direction partial power, UART, defaults, DSI/touch allocation and display branch isolation. NC_RESET cannot yet meet the powered-hang case (RR-002-26); quantitative isolation details remain provisional. | **Open:** ICD-VER-033/035 and SRS-V-016, power permutations, off-state limits, UART faults, touch/display shorts or removal while input runs. Blocks hub schematic/layout sign-off. |
| RR-002-14 | **Verified.** ICD-HUB-001/PLAT-002, SAD-069 and SRS-HW-010 specify VBUS-sensed UFP-only recovery, 2 ms nBOOT selection, no reverse feed, no effect while running, and owner-controlled jumper fallback. | **Open:** ICD-VER-034/SRS-V-012, blank eMMC, failed EEPROM path and host/power sequencing. Blocks service connector and recovery mechanism freeze. |
| RR-002-15 | **Incomplete.** ICD-CON-001/QUAL-001 add the limits rule, staged sequence and named cases; Annex J adds separate port domains. A–J still lack systematic per-limit primary provenance or explicit unknown + fixture/method entries. An unknown can be labelled and assigned a safe method without inventing a measurement. | **Open:** ICD-VER-001..016/026/030 as applicable; thresholds, abs-max, timing/skew, pull/rise and current, Saturn handshake, Maple/presence, PS/PS2 ACK and multitap, GameCube keyboard identity, Xbox return/reverse current and every inherited gate. Blocks translator/power design sign-off and applicable original-hardware connection. |
| RR-002-16 | **Incomplete.** SAD-059 marks selection pending and ICD adds R55 and VBUS/recovery criteria. R55 is only the unversioned public capabilities page, not VIA's electrical/reference design or EEPROM release/redistribution record. | **Open:** VIA revision-controlled data for rails, sequencing, clocks, pins and VBUS/OC, standalone four-port EEPROM firmware and licence/redistribution rights; ICD-VER-018/019. Blocks VL805 schematic, procurement, provisioning and redistribution sign-off. Return to Owner if evidence/terms cannot be obtained. |
| RR-002-17 | **Verified.** ICD-NET-001 removes 2 × 100 Ω and the unsupported claim; chosen terminations and transceiver must close load, bias and timing together. 120 Ω is a candidate only. | **Open:** worst-case load and ICD-VER-017/020/031, both terminations/tolerances, eleven receiver loads, far-end amplitude and edge/sampling margin. Blocks bus termination/transceiver qualification. |
| RR-002-18 | **Contradicted.** SAD-069/§8 and V-012/016 add cold-start fixtures, trial, durable writes and rollback, but the specified partitions do not fit decimal 8 GB even before reserve; fallback depends on an image-specific healthy interval and measured usable capacity (RR-002-35). | **Open:** SAD-PROTO-008/SRS-V-012/016, 20 s fixtures, power cuts through staging/trial/commit/migration, boot recovery and storage capacity. Blocks eMMC layout and bootloader freeze and A/B qualification. |
| RR-002-19 | **Incomplete.** SRS §9 adds class/profile coverage, host cases, platform/image inspections, persisted fields, abstraction and no-cause measurement; 025/032/033 mappings and 600,000-transfer criterion retained. Loss, corruption and latency acceptance still conflict across layers (RR-002-37/40). | No separate qualification gate for editing the matrix; **matrix sign-off blocked** by the inconsistent criteria. The named verification procedures themselves are unrun. |
| RR-002-20 | **Verified.** SAD-MAP-001/003 and V-002/018 distinguish unqualified transport classes, require fixture/kernel/driver/firmware and negative cases, and document output and representation limits without project-specific handlers. | **Open:** pinned image, device/driver corpus, pair/reconnect/negative and transport output results. Blocks supported corpus and Linux input image freeze. |
| RR-002-21 | **Verified.** SRS-LIC-001/V-015 and README distinguish repository licence scope from the complete distribution inventory. | **Open:** per-image/bundle/firmware inventory, notices, sources and redistribution rights including RR-002-16. Blocks hub-image publication or firmware distribution with hardware. |
| RR-002-22 | **Contradicted.** HLP §7.7 tags outputs and fences them on binding/epoch/owner/generation changes, but AP cannot derive time since NC fetch from this wire record, and the expiry rule applies to zero-duration persistent LEDs (RR-002-36). | **Open:** HLP-V-001/SRS-V-008/SAD-PROTO-009, expired events, lost STOP/NOTIFY, binding swap, NC/AP service restarts and persistent outputs on USB/BT. Blocks physical controller feedback. |
| RR-002-23 | **Contradicted.** HLP §§4/8/9 add classification order, counters and current STATE after truncation. No-sync corruption is indistinguishable from no message, early header reads and resend precedence are unspecified, and the real-time proof fails (RR-002-37). | **Open:** HLP-V-001/002, SRS-V-016/017, ICD-VER-032/033, drop/duplicate/corruption/truncation and timer/dispatch fault injection. Blocks link fault conformance. |
| RR-002-24 | **Verified** for the accepted actions: HLP STATE authority, E/P versus F/D, companion convention and README scope. Residual control issue is separate (RR-002-39). | No physical evidence gate; Phase 2 closure remains blocked by the residual issue. |
| RR-002-25 | **Verified.** SAD-026/PRP-008 and ICD resource rows distinguish divisible limits and named UART/USB exceptions, and retain variant-freeze evidence requirements. | **Open:** NC and all Xbox processors' SRAM/flash maps, pin mux, IRQ/DMA schedule and worst-case load, including simultaneous ports. Blocks NC/Xbox resource sign-off and part freeze. |

### 7.2 Phase 2 — mechanical consistency

- Ran `python3 docs/reviews/REVIEW-002/check_links.py`: **82 local targets, 0 failures**.
  The fixture checks local paths/images and Markdown anchors; external provenance
  links are not covered by that count. Primary-source checks are noted below.
- Compared the control headers and histories for all six specifications: all are
  RPN IDs, revision 0.3, draft, dated 2026-12-18, with the other five companions and
  one correction history row each. README lists those six and RVP without claiming
  its own revision. RVP applies to six plus README with its own date/revision.
  RVP lacks a history entry for its changed body (RR-002-39).
- Scanned both baselines for SRS/ICD/SAD/PS/AFS/HLP identifiers in requirement
  rows, numbered headings, symbolic section and annex titles, ranges, and
  cross-references. The row/leading-heading probe found 440 distinct tokens before
  and 447 after; manually separated inventory pointers from definitions (notably
  ICD-PWR-001/002 and ICD-DBG-001) and prose/historical IDs from unresolved IDs.
  The seven new definitions are SAD-078..080, HLP-STS-004, HLP-V-005 and
  ICD-VER-034..035; each has one authoritative definition. No active reuse of
  withdrawn IDs found. F/D prefix rules and ownership are in SRS §1; numeric
  opcodes, HLP result 12 and counters 11..13 are separate namespaces.
- Reviewed player/port/route/endpoint/channel/node/adapter and AP/NC terms across
  the set. Historical 5 V USB-C hub input, old bus rate and old adapter scope appear
  in history, not as reinstated decisions. Active baseline is RP2350-family Core,
  CM4 AP, four players, ten console annexes, 8 Mbit/s bus and 12 V hub. HLP
  heartbeat table has direction and length swapped for one row; SAD/V-016 retain
  a different loss deadline; SAD-OPEN-003 reads closed without the live VL805 gate
  (RR-002-37/39). No duplicate history blocks found. ICD's D default with explicit
  F exceptions, PS's D default and the other specifications' stated F/D conventions
  satisfy classification; E/P/O is not a class. **Phase 2 does not pass overall.**

### 7.3 Phase 4 — independent numerical recomputation

- **Preserved fixture evidence.** Executed the two scripts from `39a57af` against
  an isolated archive of `955d7e65` (including LICENSE): 79 link targets, 0
  failures; 15 HLP and 96 PS decoded/COBS items verified by the historical
  fixtures. On corrected text the original recomputation stops in `hlp_vectors`
  on V2's original 32-byte expectation. That is expected fixture obsolescence,
  not a regression. The original source, fixtures and history were not edited.
- **Corrected fixture evidence.** `python3 docs/reviews/REVIEW-002/recompute.py`:
  CRC-32C `E3069283`, six COBS edge cases, 15 independently packed HLP vectors,
  V2/V3 40 bytes and CRCs `DCAFF308`/`3638D04F`; 100 PS raw/COBS pairs including
  two minor-1 frames, plus the minor-0 refusal pair. These checks pass, but
  re-encoding printed PS bytes does not prove semantic agreement.
- **Separate checks.** `python3 -B docs/reviews/REVIEW-002/recheck.py` validates
  fixed prefixes of 12 HLP offset tables and independently checks the PS header
  and all 99 Appendix A frame bodies against opcode/service length schemas (the
  100th frame is the §2 bootstrap STATUS). PS INPUT kinds come from route context,
  not a wire tag; its variable-length shapes were checked, not every semantic value.
  Reviewed fixed and variable HLP forms: header 8 + CRC 4, IDLE 12 total,
  HELLO 40, STATE up to 198 (6 + four 45-byte entries plus framing),
  DEVICE 33–65, COMMAND/REPLY transport ceiling 268 each, NOTIFY 13/15/19/21,
  HEARTBEAT 16 AP/28 NC, and FEEDBACK/STOP 29/14. Network-state result offsets
  give `10+6r+3k+1`, at most 128 data/146 total; fourteen diagnostics counters
  give 56 data/74 total; update-state data 16/34 total. NODE_SERVICE is at most
  210 each way; NC_UPDATE is at most 208 request/27 reply by the defined PS UPDATE
  bodies. Verified the control
  and chunk offsets from the underlying PS field widths (READ/WRITE use 9-byte
  data overhead, hence 183 bytes max). **Inherited failure:** CAPS kind 0
  Appendix A response is 28 payload bytes but its schema is 27 (RR-002-38).
- **Wire and slots.** PS raw/COBS/wire maxima 218/219/220 bytes, 275 µs at
  8 Mbit/s 8N1; HLP max 268 µs at 8 MHz SPI. For PS worst INPUT, wire 217/53,
  success 462.5 µs and timeout 496.25 µs. Evaluated all success/timeout
  combinations following INPUT: FEEDBACK 761.25, STATUS 756.25, max READ 970,
  max WRITE 996.25 (hypothetical while armed, not admitted) and kind-6 CAPS 860
  µs. READ is the slowest admitted armed combination; WRITE timeout alone is
  500 µs. HELLO timeout 382.5 µs; ENUMERATE 201.25 µs per presence window and
  guard. CAPS kind 6 uses 31/37–68 wire bytes and requires at least 210 µs
  response timeout, correctly Short, with 363.75 µs timeout exchange. PS 1 ms
  cadence gives approximately 1.371/2.371 ms to installation with zero/one lost
  INPUT for the usual install-before-ACK contract, not for unconfirmed Xbox
  leaves. At one chunk/4 ms, accessory exports of 32/128 KiB take 180/717
  chunks, 0.720/2.868 s before setup; about 80.8/321.8 ms at maximum READ
  exchange time in maintenance. HLP nominal non-STATE/STATE pair leaves
  24 µs including ≥20 µs gap; management leaves 64 µs. Two legal consecutive
  max STATEs need at least 416 µs, so normal allocation **fails desk proof**.
- **Clocks and counters.** UART divisor `1+11/64` exactly; worst relative
  ±100 ppm drift 200.020 ppm, bit 125 ns. RP2350 PL022 slave limit 150/12 =
  12.5 MHz, so 8 MHz uses 64% of nominal ceiling, not a DMA timing proof.
  Slow adapter lease plus neutralisation: `(100+1)/.99 = 102.020 ms`; fast NC
  guard `110/1.01 = 108.911 ms` gives 6.891 ms margin; fast ACK drain at
  2 ms nominal is 1.980 ms (still above a 1 ms local neutral bound, but not
  permission to treat early ACK as a confirmed inhibit). HLP real-time loss
  does **not** close at ±1% (RR-002-37). Counter horizons: u32 AP microseconds
  71.58 min; at 1 kmessage/s HLP seq wrap/half-range 65.536/32.768 s and
  command IDs exhaust after 65.535 s; binding reuses after 65,536 changes
  (no change rate specified); PS u32 transaction IDs at 2,000/s 24.855 d
  (roll over earlier), and per-port samples at 1,000/s 49.710 d. HLP diagnostic
  counters saturate; rates, and therefore saturation horizons, vary by fault.
- **Electrical and simultaneous resources.** Recomputed the all-port GPIO,
  PIO and DMA figures; entries below are used counts, with PIO/DMA ceilings
  12/16 per MCU. FRAM 32/128/512-byte payloads transfer in 7.68/28.16/110.08
  µs at 37.5 MHz with 4 command/address bytes, with contended bounds
  46.08/496.64 µs. Four FRAM chips consume seven GPIO and each holds three
  image regions (96 of 128 KiB N64; 384 of 512 KiB VMU).

  | Console / controller | Simultaneous GPIO / available | PIO / DMA used | USB devices on MCU |
  |---|---:|---:|---|
  | NES | 16/30 | 2 / 4 | — |
  | SNES incl. multitap | 18/30 | 3 / 4 | — |
  | Mega Drive incl. Team Player | 25/48 | 3 / 4 | — |
  | Saturn | 24/48 | 3 / 4 | — |
  | N64 | 25/48 | 4 / 6 | — |
  | GameCube | 18/30 | 4 / 4 | — |
  | Dreamcast | 33/48 | 4 / 10 | — |
  | PlayStation | 20/30 | 2 / 4 | — |
  | PS2 incl. multitap | 25/48 | 3 / 4 | — |
  | Xbox gateway + 3 leaves | 16/30 + 3 × 6/30 | 0 / 6 + 3 × (0 / 2) | 4 × 1/1, separate domains |
  | Hub NC | 15/30 | 0 / 6 | 0; UART 2/2 exception |

  Ordinary console-side budget 131 mA at 3.3 V (0.432 W at the loads);
  Xbox four MCUs alone allocate 240 mA at 3.3 V across ports, not a
  connector-current claim and not a shared supply. Xbox serialization
  96 µs minimum consumes at least 48% of the 200 µs refresh interval;
  no confirmation/endpoint/headroom measurement. Bus loop 0.675 Ω,
  0.304 V drop at 450 mA and at least 4.792 V far end in the model; 294.4 mA
  old load allocation. Old 2 × 100 Ω gives 50 Ω before bias/receivers and
  0.218 V nominal worst-low-supply bias across 50 Ω. New illustrative
  2 × 120 Ω with nominal bias alone gives 56.95 Ω and about 0.259 V
  at 5.096 V (before receiver load/tolerances); there is not a closed
  selected-part budget. Hub allocation 23.5515 W rail, 26.1683 W/2.181 A
  at 12 V; 2.423 A at 10.8 V, nominal only. The unresolved worst-case
  parts, connector limits and all-port current/signal margins are not inferred.
  eMMC partition sum is 7.5 GiB, or 8,053,063,680 bytes, over a nominal
  8,000,000,000-byte device before reserve and overhead.

**Phase 4 does not pass overall.** The calculations above and the scripts cover
the published framing/length, timing, timer, counter and resource budget checks.
They do not certify every PS prose field value against an independent semantic
golden encoder, or replace component, console and timing evidence.

### 7.4 Changed-area walkthrough — Phases 5–9

| Phase | Desk check and outcome |
|---|---|
| 5 — lifecycle | Cold NC still waits BOOT_GUARD before a fresh PS session; HLP restarts do not themselves create a new PS owner. AP restart adopts NC state, neutralises until fresh DEVICE/STATE, and does not restore persisted live input. Steady lease, revoke/drain and lost-reply/guard arithmetic are intact. Replayed first/new HELLO, final HELLO loss, interrupted ARM/amendment, automatic selection between NO_OWNER observation and RUN assertion, lost management reply and powered AP hang as state traces. The gaps are in RR-002-26..33 and 37. UI-service failure alone remains isolated in the design; fault injection was not run. |
| 6 — electrical | Examined updated console limits rule and qualification sequence against all ten annexes, including NC_RESET, unpowered AP/NC I/O, touch branch, VBUS on both USB interfaces, NET_PWR fault containment and Xbox cross-port domains. Retained all inherited original-hardware gates. Specify a passive sensing setup and current-limited high-Z entry checks before escalating to driven tests; wording about qualification before connection is not permission to attach an unqualified adapter. Xbox cadence, unpowered checks, console current, loading and translator thresholds are not desk approvals. |
| 7 — input | Checked dependencies of freshness, USB topology, transport corpus and output fence: all four logical players retained, device replacement checked against route capabilities, absent device stays neutral. No new console peripheral mode added. Six-key rollover, pedal/clutch, wheel and feedback reductions are stated; untested BT classes are not claimed qualified. Boot/USB topology tests need both drive and four-input cases; output expiry still conflicts with persistent LEDs. |
| 8 — platform | Used the dated primary-source inventory in §6 as the unchanged platform baseline (RP2350 RP-008373-DS Release 9 incl. errata, Arm PL022 DDI 0194H, CM4 RP-008168-DS Release 4, display RP-010430-MM Oct 2026, TI SLOS581J Aug 2023). Rechecked the [CM4 publisher datasheet](https://pip.raspberrypi.com/documents/RP-008168-DS-cm4-datasheet.pdf) for nBOOT low within 2 ms of +5 V rising. That timing is an input to, not evidence for, the carrier circuit. R55 supports four-port/xHCI/PCIe capabilities only; no VIA electrical datasheet, reference design or standalone firmware/rights evidence reviewed. No different MCU/AP is selected. GPIO/PIO/DMA/USB counts do not prove mux, A4 mitigation, XIP/IRQ latency, rail behaviour, DSI routing, off-state isolation or firmware provisioning. |
| 9 — completeness | Checked affected acceptance rows against changed authority, persistence through update/migration and release/licence requirements. SAD-OPEN-021 still names hub mechanical design as its blocked activity; fixture for enclosure, vent/fan, antenna and thermal evidence is still due. SAD-OPEN-003's past decision is not component qualification. Unresolved criteria and release/measurements below remain open. |

### 7.5 New or remaining discrepancies and proposed solutions

New entries are Reviewer remarks, **unanswered and unresolved**. Proposals below
do not amend the specifications or authorize a correction.

| ID / severity / category | Evidence and locations | Proposed solution; earliest activity blocked |
|---|---|---|
| RR-002-26 / S1 / Correction | HLP §3 allows reset up to 100 ms after NO_OWNER, unless another state has arrived. Between the reply and assertion the NC can auto-arm; NOTIFY can be delayed/lost. ICD-LINK-001's default-off pull and 5 ms filter do not stop a powered hung AP pin held asserted. | Bind reset authorization atomically to the NC ownership state, interlock auto-selection and arming until it expires, and qualify the powered-hang case without relying on AP code. If it cannot be guaranteed, keep the line disabled and return the physical-service option to Owner. Blocks enabling NC_RESET. |
| RR-002-27 / S1 / Correction | PS §6 mandates install-before-INPUT-OK and inhibit-before-REVOKE-OK. Annex J's early OK does not show leaf installation or inhibition. PS and SAD normally interpret OK as confirmed revoke, and no distinct wire signal tells the hub to take the uncertain side of the guard or whether an in-flight leaf can still present old input. | Define an authoritative PS/Annex J acceptance contract and distinguish gateway acceptance from confirmed neutralisation; until proven, use the conservative uncertain-ownership guard for unconfirmed revoke. Specify late-leaf fencing and reconcile timing criteria with SRS-PERF-001/006. Measure all ports, queued endpoints, skew and broken/late/missing forwarding independently. Blocks original Xbox attachment and qualification. |
| RR-002-28 / S2 / Correction | HLP-V-002 uses 50 ms + 2 ms for four source faults without defining the last eligible STATE/producer observation, dispatch or real clock tolerance. A positive producer confirmation can still qualify a transmission after producer failure. READ_NETWORK_STATE's transition result is consumed on read; a lost reply and new session can erase it before the AP receives it. An early return cannot tell whether a transition is still being resolved. | Define timestamp/budget origins and a bounded test for each source fault; add pending and replayable transition outcome tied to an acknowledged identity, prohibiting live/reissue until reconciled. Blocks armed gameplay and transition acceptance (RR-002-01/03). |
| RR-002-29 / S2 / Correction | HLP-TRN-002/§8: a new complete sample can arrive just after a max STATE starts, then require another max STATE; 198 + 20 + 198 = 416 µs before overhead. Periodic freshness traffic also produces STATE. The suggested reduction of non-STATE content cannot remove this path. HLP uses a maximum criterion for SRS-PERF-004's 4 ms percentile requirement. | Specify and verify admission, coalescing/fragmentation or provable STATE arrival/sizes that bound **both** adjacent transfers and sample age without starving DEVICE/commands; reconcile 4 ms percentile/report-max separately from profile ceiling. If impossible, return allocations to Owner. Blocks Linux/SPI scheduling freeze. |
| RR-002-30 / S2 / Correction | HLP-FRM-001 sequence filtering precedes payload/epoch checks. If an NC restarts at sequence 0 while the AP last accepted 100, generic filtering rejects the first HELLO as old, unless the §4 sequence-reference sentence implicitly exempts it. Exempting all CRC-valid HELLOs allows a delayed old epoch with a different value to be mistaken for another restart. FRM-004 requires an announcement, but FRM-005 bootstrap is unconditional only while the AP is not UP. A new NC and still-UP AP need explicit first exchange/recovery rules. | Define early HELLO validation and sequence reset once a fresh challenge/echo is proven; reject stale epochs and define transferable bootstrap and one-sided UP/LOST recovery. Specify the sequence/cache reset boundary, DEVICE-before-live ordering and bounded handshake test under sustained input. Blocks interoperable restart and version negotiation. |
| RR-002-31 / S2 / Correction | HLP-TRN-004 can abandon before the Owner's completion-bound-plus-150 ms deadline when three retries receive no response. TRN-006 compares exact *argument* bytes, not necessarily opcode; two zero-argument commands with the same ID could alias. The rule only mentions in-flight/cached ID, not a stale ID with a newer sequence after cache replacement. HELLO's epoch lifetime also conflicts with rekey without endpoint restart. | Bind ID to the complete command identity, reject stale IDs (retain a high-water mark with an explicit BUSY rule), define abandoned in-flight work and retry windows, and coordinate rekey and reconciliation without ID reuse. Blocks retry and persistent-command clients. |
| RR-002-32 / S2 / Correction | HLP §7.4 persists target slot/version/digest, but 0x33 returns no digest/activation ID or last target slot; a previous successful activation and a failed new request for another image with the same version are indistinguishable by version alone. ACTIVATE resets on delivered OK or after 100 ms *if no transfer occurs*; transfers carrying a truncated or undelivered reply are not clearly covered. | Expose durable activation identity and target/running identity sufficient for the AP to reconcile that request, define commit/reset linearisation and a bounded fallback even if transfers occur without a valid reply, and keep physical enable/rollback tests. Blocks NC update availability. |
| RR-002-33 / S2 / Correction | PS §§8/8.1 issues a live-snapshot token already WORKING for up to 2 s and CLOSE refuses WORKING; HLP §7.8 calls OPEN abortable and export never delays automatic selection. A lost OPEN reply can leave no known token to QUERY/CLOSE, and after AP return STATE `detail` expects the client to name an operation despite a potentially unknown token. | Define NC ownership of the PS exchange and durable/recoverable operation identity, including unknown-token, WORKING live snapshots, reset, timeout and terminal cleanup. Reconcile selection precedence with the PS ARM/maintenance preconditions and preserve unrelated adapters. Blocks concurrent export and maintenance arbitration. |
| RR-002-34 / S2 / Correction | ICD-PWR-001 budgets 36 W across a 10.8–13.2 V range; 36 W at 10.8 V requires 3.33 A vs ICD-VER-025's 3 A. ICD permits NET_PWR to shut down safely under a 5 V fault, but V-025 asks for it never to leave the transceiver range. Ten minutes of reverse polarity/20 V is not proof of indefinite survival. | Bound current and power at each input voltage with margin; define safe off, no backfeed/drive while off, and recovery acceptance; support indefinite fault claims with steady-state/ratings analysis plus bounded thermal tests. Blocks supply/converter qualification. |
| RR-002-35 / S2 / Correction | SAD §8 initial 8 GB eMMC partitions sum to >8 GB without reserve. Trial-commit test also needs a recorded health interval and defined conditions for a successful trial when no controller/console is available. | Budget against measured usable bytes of supported SKU including boot metadata, filesystems, update/staging and reserve; define boot-health vs external readiness and fault-test commit and rollback. Blocks eMMC layout/boot qualification. |
| RR-002-36 / S2 / Correction | HLP §7.7 requires AP expiry since NC fetched the PS event with no age, remaining duration or timestamp on wire. PS kind 5 sets persistent keyboard LEDs with duration 0, making every positive-age LED event expired under a literal duration rule. | Specify a timed-effect lifetime representation or a proven bounded age at handoff with remaining duration; exempt persistent state from timed expiry and fence by binding/session/owner and generation, including lost STOP and service restart. Blocks feedback enablement. |
| RR-002-37 / S2 / Correction | HLP-STA-003 at ±1% allows a local 50 ms to expire at 49.505–50.505 ms before dispatch; adding 1 ms gives up to 51.505 ms. Raising the local threshold to 50.5 ms to enforce the lower bound gives up to 52.010 ms with a 1 ms check. SAD-057 and SRS-V-016 still demand loss within 50 ms. HLP-FRM-001 cannot inspect `length` for a 1–5 byte sync-prefixed transfer; invalid sync is uncounted even if caused by corruption. FRM-004 and TRN-003 disagree on which cut-short messages are resent unless the transport exception is explicit. | Allocate one real-time loss/dispatch bound with a calibrated/tighter timebase and sufficient check budget, flow it to SRS/SAD and account separately for ≤2 ms to adapter. Define short-header checks, intentional no-message vs observable corruption, and permitted retry/replacement cases; align test counters accordingly. Blocks liveness and link fault conformance. |
| RR-002-38 / S2 / Correction | **Inherited**, identical at both commits: PS §5 kind-0 CAPS layout is 27 bytes including kind/index; Appendix A response is 28. Its CRC and COBS are valid, which explains why both existing fixtures accept it. | Resolve against the schema owner and independently encode a corrected vector from named fields; keep minor-version compatibility explicit. Blocks PS codec acceptance, not evidence of a CAPS kind-6 regression. |
| RR-002-39 / S4 / Correction | RVP amended without a dated change-history row despite its Phase 2 rule; HLP §7 HEARTBEAT direction/length cells swapped relative to §7.6. SAD-OPEN-003's closed status does not point to the new primary-evidence gate in SAD-059. | Bring process history and table labels into alignment; link the recorded VL805 choice to its open evidence gate without reopening the choice. Blocks Phase 2 closure. |
| RR-002-40 / S3 / Correction | SRS-V-017 disallows transfers in a no-new-input window other than heartbeat/refresh even if DATA_READY or a repair cause exists (HLP-TRN-001); it also requires all corruption counted, inconsistent with the no-sync rule. HLP-V-003 names a maximum; HLP §8 extends a maximum pass criterion to SRS's end-to-end percentile. | Define idle fixture preconditions and an explicit permitted-cause list, align corruption expectations with observable fault classes and separate allocation maxima from end-to-end percentile/reporting. Blocks verification-matrix sign-off. |

### 7.6 Exit criteria and permission to proceed

1. **No open S1 for activity about to start — not met for gated activities.**
   Do not begin armed HLP play, enable NC_RESET for a hub that could own a console,
   enable operational route/owner transitions, or attach the Xbox adapter to an
   original console. All four original S1 evidence gates are open and their
   desk issues are not closed. Inherited electrical gates block other original
   hardware attachments as applicable. RPN-RVP §9 separately requires a full
   review before first attachment to a new adapter/hub design.
2. **No unanswered remark — not met.** All 25 original remarks were answered
   (8 specification corrections verified, 9 incomplete, 8 contradicted).
   RR-002-26..40 are unanswered. Their presence does not alter the original
   Owner dispositions.
3. **Every deferred remark has an owner and blocked activity — met for the
   existing carry-forward.** No formal REVIEW-002 Owner Defer; §5's carried
   items remain with the project owner. In addition to the per-remark table:
   commissioning UID/entropy, address persistence and physical-enable tests
   gate commissioning conformance (SRS-V-013); all-port specialised modes and
   multi-console isolation gate the corresponding console/installation
   qualification (SRS-V-009/011, ICD-VER-010..016/022/026/030); thermal,
   enclosure, antenna, fan and installation evidence gate mechanical freeze
   (SAD-OPEN-021/PROTO-007); cadence/signal margin and full-power safety gate
   bus/hub conformance (SAD-PROTO-004/005/007, ICD-VER-012/017/020/024/025/027/031).
   No new deferral granted by the Reviewer.
4. **Phase 2 and Phase 4 pass — not met.** Link and codec fixtures pass in their
   applicable configurations, but document-control/consistency, semantic size,
   timer, HLP scheduling and eMMC capacity checks have unresolved discrepancies.

**May proceed:** desk analysis, non-driving simulation, fixture design and isolated
bench work that does not assume the disputed interfaces or require original-hardware
attachment. Evidence requests such as obtaining controlled VIA documents and
preparing a licence inventory can proceed. **May not proceed to sign-off:** affected
implementation freezes, electrical/ownership enablement, original-hardware
connections, update/feedback qualification and release activities identified above.
No unrun test is passed. Only this review addendum and its supplemental checker
were added to the working tree; no specification, PDF or commit was made in this
re-review. The Reviewer stops here.

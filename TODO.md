# TODO - open points needing analysis (temporary working note, no document control)

Send the conclusions back so the specifications and PDFs can be updated.

## 1. HLP-OPEN-021 - link allocation while management traffic runs

With 256-byte management chunks a controller state can wait about 0.49 ms, above the
0.3 ms link allocation.

Read:
- [HLP section 8, timing and "Link allocation check"](docs/HLP.md#8-hlp-timing)
- [HLP section 7.8, management transfers](docs/HLP.md#78-management-transfers)
- [HLP section 11, options](docs/HLP.md#11-open-items)

Options: 64-byte chunks while an owner is armed (about 0.29 ms); faster SPI clock (up to
12.5 MHz); exclude management waiting from the 0.3 ms allocation.

Conclusion: _

## 2. SAD-OPEN-009 - confirm the RPN-HLP layouts (then HLP-OPEN-020 vectors)

Read:
- [HLP section 4, message format, transfer sizing, sequence numbers](docs/HLP.md#4-hlp-frame-transfer-and-message-structure)
- [HLP section 7, messages](docs/HLP.md#7-hlp-msg-messages), especially
  [7.2 STATE](docs/HLP.md#72-hlp-data-state-state) and
  [7.4 COMMAND, REPLY and result codes](docs/HLP.md#74-command-and-reply)
- [SAD-OPEN-009](docs/SAD.md#open-decisions) (CRC-32C, `SAD-PRP-009`; record representation, `SAD-PRP-007`)

Conclusion (confirm or list changes): _

## 3. SAD-OPEN-005 - Bluetooth reference devices

Read:
- [SAD-MAP-001 acceptance corpus](docs/SAD.md#sad-map-001-mappings-capability-ownership-and-accepted-hid-devices)
- [SAD-OPEN-005 and SAD-PROTO-002](docs/SAD.md#12-open-engineering-decisions-and-validation)

Conclusion (devices: at least one Classic and one BLE gamepad; keyboard, mouse, wheel as
wanted): _

## 4. SAD-OPEN-021 - hub mechanics

Read:
- [SAD-076 and SAD-OPEN-021](docs/SAD.md#3-design-decisions)
- [ICD section 9, hub baseline](docs/ICD.md#9-icd-hub-001-hub-electrical-baseline),
  [9.2 antenna](docs/ICD.md#92-icd-bt-001-bluetooth-input),
  [9.3 touchscreen](docs/ICD.md#93-icd-ui-001-touchscreen)
- [ICD-PWR-001, power and heat budget](docs/ICD.md#icd-pwr-001-hub-power)

Conclusion (enclosure, display mounting, antenna position and cable, fan control): _

## 5. Next step after items 1 to 4 are closed - formal review REVIEW-002

Run this only once items 1 to 4 have been applied and committed. Use the prompt below as
is in a new session.

```text
Perform a full specification review of the RPN document set, REVIEW-002, strictly
following docs/REVIEW-PROCESS.md (RPN-RVP). You are the Reviewer: do not edit any
specification during the review; raise remarks and propose solutions only.

Trigger: architecture revision 0.3 introduced the RPN Controller Hub (Raspberry Pi CM4
application processor plus RP2350 network controller, joined by the hub link), a new
specification RPN-HLP, and PS wire version 1.1 (CAPS kind 6). RVP section 9 requires a
full review for a platform change and for a protocol minor change.

Inputs and entry criteria (RVP section 3):
- Record the reviewed commit (git rev-parse HEAD) and confirm the working tree is clean.
- Documents: docs/SRS.md, ICD.md, SAD.md, PS.md, AFS.md, HLP.md, README.md and
  REVIEW-PROCESS.md, each with ID, revision, status and date.
- Previous review: REVIEW-001 is no longer in the tree; recover it with
  "git show 2d6279e^:docs/reviews/REVIEW-001.md" and check that every remark has a
  disposition, or carry the remark forward.
- Owner constraints this cycle: the RP2350 family for every RPN Core processor; the
  Raspberry Pi CM4 (1 GB RAM, 8 GB eMMC, wireless) as the hub application processor; Linux
  kept out of the bus real-time domain; the network controller keeps the current owner
  armed with neutral input on every port when the application processor is lost
  (SAD-057); relaxed timing for Bluetooth input (SAD-067); the hub allocation of SAD-068;
  a 12 V 3 A supply (SAD-049); Wi-Fi disabled (SAD-055); the decisions recorded in the
  change histories of 2026-12-11 to 2026-12-16 and in TODO.md items 1 to 4.

Method: perform RVP phases 1 to 9 in order, with emphasis on:
- Phase 2: link and anchor check across all documents; companion lists including
  RPN-HLP; HLP-* identifiers declared in the SRS identifier rule; withdrawn IDs (SAD-020,
  SAD-046) not reused; adopted SAD-PRP-* and closed SAD-OPEN-* / HLP-OPEN-* entries no
  longer referenced as open; stale wording (single-RP2350 hub, USB-C 5 V supply, four
  buttons, colour LCD, "five specifications", wire version 1.0).
- Phase 3: traceability for the new and changed requirements (SRS-SYS-013..014,
  IN-012, IN-013, IN-023..024, LINK-001..007, REL-003..005, UI-001, UI-003, UI-008,
  HW-005, HW-007, HW-010, PERF-001, PERF-004, PERF-007, CFG-002..004, UPD-006,
  NET-016, EXT-002) through SAD, ICD and HLP to SRS-V-001..018, ICD-VER-018, 025, 032,
  033 and HLP-V-001..004.
- Phase 4: recompute independently, with scripts kept in the record: HLP message sizes
  and transfer times at 8 MHz (largest STATE, largest message, worst wait behind
  management traffic) against the 0.3 ms link allocation and the 1 ms hub-processing
  target; heartbeat and loss-detection arithmetic against SRS-IN-013 and SAD-057; the
  ICD-PWR-001 power budget and its 73 % share of 36 W; the network-controller GPIO, DMA
  and UART budget in ICD-HUB-001; PS CAPS kind 6 entry sizes against the 192-byte payload
  and the 1024-entry bound; existing PS vectors still valid under minor 0.
- Phase 5: add these walk-throughs to the eight of RVP section 4: application processor
  hang, reboot and power loss with an owner armed, and its return; UI crash with input
  flowing; hub-link corruption, truncation, duplication, version mismatch and
  heartbeat loss; network-controller reset seen from the application processor;
  NC_RESET misuse; a command whose reply is lost, IN_PROGRESS and BUSY paths; a
  management transfer interrupted by a controller state; network-controller update
  over the link with a lost reply and without the recovery button; Bluetooth device
  loss under relaxed timing.
- Phase 6: the hub link electrical boundary (ICD-LINK-001: SPI mode 3, DATA_READY,
  NC_RESET driver, UART, power states and back-powering), the barrel-jack input and
  its protection, the VL805 and VBUS switching, and the touchscreen connection.
- Phase 7: input coverage over Bluetooth, and the kernel-driver policy for devices
  outside the HID subset (SAD-022).
- Phase 8: check every CM4, Touch Display 2, VL805 and RP2350 PL022 slave-mode statement
  against current primary datasheets (ICD-PLAT-001, ICD-PLAT-002, ICD-REF-001 R1, R52 to
  R54); record the revisions consulted.
- Phase 9: completeness of the Controller Hub: start-up and shutdown, persistence,
  update and recovery of both hub processors, wireless security, licensing of the Linux
  image and third-party software (SRS-LIC-001), and every remaining open item naming
  the activity it blocks.

Output (RVP section 7): create docs/reviews/REVIEW-002.md from the template in RVP
appendix A, with the header, summary and counts by severity and category, items
verified without remark, all remarks in the RVP section 5 format (IDs RR-002-nn,
Owner response left empty), the disposition table, deferred remarks carried forward
from REVIEW-001, and a checklist coverage statement listing every phase performed
and anything not performed with the reason. Put recomputation scripts inline or under
docs/reviews/REVIEW-002/. Do not regenerate the PDFs and do not commit; when done,
summarise the remark counts and the S1/S2 remarks, and stop for the owner's responses.
```

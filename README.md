<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/rpn-logo-dark-bg.png">
  <img alt="RPN - Retro Peripheral Network" src="docs/assets/rpn-logo-light-bg.png" width="480">
</picture>

# retro-peripheral-network
A universal control interface for retro consoles, translating modern input devices into authentic console peripherals through modular adapters and a shared network.

RPN has two cooperating subsystems:

- **RPN Core**: the embedded RS-485 peripheral network of RP2350 nodes: the console
  adapters and the bus master that distributes controller input to them. It is
  independent of Linux.
- **RPN Controller Hub**: a Raspberry Pi Compute Module 4 that manages USB and Bluetooth
  peripherals, normalises their input and provides a touchscreen interface, plus an
  RP2350 network controller that masters the RPN Core and keeps it running without the
  CM4. The two processors are joined by the hub link.

## Specifications

All specifications are **Revision 0.3, Draft for review** (architecture revision
introducing the Controller Hub). The wire protocol is version 1.1 (a backward-compatible minor that adds
console names for the hub touchscreen); the hub link protocol is version 1.0.

| Document | ID | Purpose |
|---|---|---|
| [System Requirements Specification](docs/SRS.md) | RPN-SRS | Required behaviour and verification criteria |
| [Interface Control Document](docs/ICD.md) | RPN-ICD | Electrical, physical and hardware boundaries, the console capability baseline and one annex per console |
| [Software Architecture Description](docs/SAD.md) | RPN-SAD | System architecture (RPN Core and Controller Hub), components, design decisions, hub link, scheduling, ownership, lifecycle and open decisions |
| [Protocol Specification](docs/PS.md) | RPN-PS | Shared-bus wire protocol and its message vectors |
| [Adapter Framework Specification](docs/AFS.md) | RPN-AFS | Reusable adapter software framework and console-driver contracts |
| [Hub Link Protocol Specification](docs/HLP.md) | RPN-HLP | Protocol of the link between the hub's CM4 and its RP2350: rules, message layouts and vectors |

Start with the [system architecture](docs/SAD.md#1-architecture-intent), the
[design rationale](docs/SAD.md#2-design-rationale) and the
[design decisions](docs/SAD.md#3-design-decisions). Undecided items and the planned
prototyping are in [SAD section 12](docs/SAD.md#12-open-engineering-decisions-and-validation);
the effect of the Controller Hub on earlier decisions is in
[SAD appendix A](docs/SAD.md#appendix-a---revision-impact-of-the-controller-hub-informative). Requirements are classified as
functional (F) or derived (D) in [SRS section 1](docs/SRS.md#1-purpose-and-interpretation).

### Document control

Every change to a specification updates its revision field when the revision changes,
its date, and adds one row to its change-history table describing the change; companion
lists and the tables of this README are kept consistent, and the PDFs are regenerated.
This README is not a specification: it has no revision or date of its own and follows the
specification set. Each specification lists the other five as companions; this README
lists all six and the review process. Each specification states how its normative
statements are classified (F or D, [SRS section 1](docs/SRS.md#1-purpose-and-interpretation));
maturity flags such as the ICD's E, P and O are not classifications.
Withdrawn identifiers are listed in [SRS section 1](docs/SRS.md#1-purpose-and-interpretation)
and never reused.

### PDF editions

Formatted PDFs of the six specifications live in [docs/pdf/](docs/pdf/): one file per
document plus [RPN-specification-set.pdf](docs/pdf/RPN-specification-set.pdf), which
combines all six with a shared contents page. Links between the individual PDFs open the
sibling files; links in the combined set stay inside it. The Markdown files remain the
source of truth.

After editing a specification, regenerate and commit the PDFs:

```sh
tools/pdf/build-pdf.sh
```

The build needs [pandoc](https://pandoc.org/) and [Typst](https://typst.app/)
(tested with pandoc 3.7 and Typst 0.15). It uses only the fonts bundled with
Typst, so the output is the same on every machine.

## Review process

This document is not an engineering specification.

| Document | ID | Purpose |
|---|---|---|
| [Specification review process](docs/REVIEW-PROCESS.md) | RPN-RVP | Repeatable review method, roles and correction cycle |

## Licence

The specifications and other documentation are licensed under CC BY 4.0 and the tools
under the MIT licence; see [LICENSE](LICENSE). This licence covers the documentation and
tools in this repository only. A distributed hub image, provisioning bundle or firmware
release carries third-party components under their own licences, listed in the release
inventory that accompanies it (`SRS-LIC-001`).

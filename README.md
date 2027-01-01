<h1 align="center">Panto</h1>
<p align="center"><strong>Camera-free smart glasses</strong> &nbsp; · &nbsp; Matte black &nbsp; · &nbsp; E1 design concept</p>

![Panto in matte black with clear round lenses and slim tapered temples against a pearl grey background](assets/studio-hero.png)

<p align="center">
  <a href="docs/gallery.md"><strong>Studio gallery</strong></a> &nbsp; · &nbsp;
  <a href="engineering/E0_bench/START_HERE.md">Caption demo</a> &nbsp; · &nbsp;
  <a href="engineering/E1_Report.pdf">Engineering report</a> &nbsp; · &nbsp;
  <a href="archive/README.md">CAD history</a>
</p>

## A caption in your line of sight

Panto explores how to put a short line of text in both eyes while keeping the silhouette of everyday glasses. The design pairs two miniature projectors and clear waveguides with open-ear stereo audio and two microphones. A paired phone would handle speech, translation and AI features.

![Studio portrait showing the proposed Panto frame and slender temple on a face](assets/studio-portrait.png)

## Matte black, up close

A narrow champagne-toned band marks each hinge. The slim black bridge leaves room for adjustable clear nose pads. The front stays free of cameras.

<p align="center">
  <img src="assets/studio-hinge.png" width="49%" alt="Matte texture and brushed champagne-toned band at the hinge">
  <img src="assets/studio-bridge.png" width="49%" alt="Slim arched bridge with clear adjustable nose pads">
</p>

*AI-generated studio concepts. Fit and materials remain open. Project owner and maintainer [@Wiki1998-dev](https://github.com/Wiki1998-dev).*

> [!IMPORTANT]
> **E1 · Feasibility study.** The offline caption demo works with sample text. Physical displays, Bluetooth audio, batteries and the assembled frame still need bench testing. No revision is cleared for fabrication, charging or wear.

## Try it in a minute

1. Download the repository with **Code → Download ZIP** and extract it.
2. Open [Start.html](engineering/E0_bench/Start.html) locally. Enter a sample caption of up to 19 printable ASCII characters.
3. Switch between 500 × 380 and 640 × 480. Compare both previews and export a PNG.

The preview runs offline. The [optional Bluetooth test](engineering/E0_bench/START_HERE.md) uses an ESP32-S3 to echo synthetic text. It cannot verify display alignment or audio.

## What fits inside the frame?

![Concept cutaway showing proposed electronics along the inside of both temples](assets/cutaway.png)

*The cutaway illustrates proposed component locations. The hardware has yet to be assembled.*

![Dimensioned conceptual temple section with microphone, electronics, battery, audio and antenna zones](assets/temple.svg)

The test section leaves **7.8 × 4.8 mm** inside the arm. A 6 mm speaker allowance fits vertically. A 14 mm long bay would hold just 0.52 cc before the speaker goes in, so acoustic testing matters as much as the package dimensions.

[Open the STEP section](engineering/Fit/Arm_section.step) · [Inspect the dimensions](engineering/Fit/Zones.csv) · [Read the fit review](docs/Slim_Panto_Fit_Check.pdf)

## System design

| Function | Proposed approach | Next check |
| --- | --- | --- |
| Display | Two JBD Hummingbird Mini III engines with matched waveguides | Confirm lens geometry, host interface and two-eye timing |
| Voice and media | Microchip BM83 development board, then evaluate IS2083BM-232 | Test music, phone calls and simultaneous caption data |
| Sound | Two PUI speakers and two Infineon IM70A135 microphones | Measure leakage, wind noise and echo in the arm |
| Control | Local caption rendering with an STM32U5 candidate | Confirm whether the projector retains partial updates |
| Power | Two 80 mAh energy equivalents for modeling | Verify protected pack size, peak loads and heat |
| Software | Paired phone for speech and AI with optional cloud processing | Verify permissions, microphone selection and reconnection |

[Component evidence](engineering/Candidates.csv) · [Architecture and data flow](docs/architecture.md) · [Twelve bench checks](engineering/Bench_plan.csv)

## Engineering history

<p align="center">
  <img src="assets/H8_ThreeQuarter.png" width="49%" alt="H8 CAD render with open arms and rear housings">
  <img src="assets/H8_Closed.png" width="49%" alt="H8 CAD render in a folded pose">
</p>

*H8 CAD study, open and folded. Its rear housings explain why the current design needs a new electronics layout.*

The [historical archive](archive/README.md) preserves H7 mechanical and electrical work, the H8 frame redesign and a retired H9 camera experiment. [Compare the first two designs](docs/H7_H8_CAD_Review.pdf) or [browse the full gallery](docs/gallery.md).

## Reproduce the results

Run from the repository root with Python 3.10+ and Node.js 18+.

```sh
python -B engineering/E0_bench/checks/test_peripheral.py
node engineering/E0_bench/checks/test_preview.cjs
python tools/verify.py
```

The checks exercise the simulated receiver, preview logic, energy model and archive integrity. See the [engineering guide](engineering/START_HERE.md) for optional CadQuery and physical bench procedures.

## Project notes

- [Power and manufacturing assumptions](docs/estimates.md) explain what drives runtime and build cost.
- [Supplier questions](engineering/Requests) cover optical, acoustic and battery interfaces.
- [Ownership](OWNERSHIP.md) identifies the project account and explains reuse.

**Next milestone · E2** — Demonstrate music and call switching while delivering numbered captions. Confirm the optical interface before committing to a custom PCB.

[![Panto viewed straight on in a dark teal studio. Open the full gallery.](assets/studio-nocturne.png)](docs/gallery.md)

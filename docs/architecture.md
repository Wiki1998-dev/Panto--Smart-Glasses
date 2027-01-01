# How a caption reaches the lenses

[Project home](../README.md) · [Bench plan](../engineering/Bench_plan.csv) · [Interface calculations](../engineering/Model/Pixel_budget.csv)

## Intended product

```mermaid
flowchart TD
    Phone["Paired phone · AI and translation"]
    Radio["Bluetooth audio and data"]
    Host["Caption renderer"]
    Eyes["Two optical engines"]
    Guides["Left and right waveguides"]
    Mics["Two microphones"]
    Amp["Stereo amplifier"]
    Drivers["Open-ear speakers"]
    Phone <-->|"Calls and music"| Radio
    Phone -->|"Caption text over BLE"| Radio
    Mics --> Radio
    Radio --> Amp --> Drivers
    Radio -->|"Host interface to verify"| Host
    Host -->|"Pixel data"| Eyes --> Guides
```

This diagram proposes a shared Bluetooth path. The current E0 bench uses a separate BLE receiver. If the selected audio firmware cannot carry application data during calls, assess a separate control radio and its space and power cost.

## Where the prototype stops

E0 stores a short message in two logical buffers. It acknowledges a write and clears stale text after a timeout or disconnect. A real phone app, protected transport, multilingual captions, audio processing and optical output are still open. Keep personal data off the unauthenticated demo.

A pair of 500 × 380 engines receiving independent 8-bit images at 30 frames per second would require 91.2 Mbit/s of payload. A retained 128 × 32 window updated ten times per second would require 0.655 Mbit/s across the pair. Both calculations omit overhead. The controller choice hinges on which update modes the actual modules support.

## E2 acceptance criteria

1. Confirm microphone routing, call priority and music recovery on the intended phone.
2. Run the numbered-message test during music and calls. Record loss, duplication and timing.
3. Obtain revision-specific optical drawings, approved drive conditions and a supported host protocol.
4. Use a vendor-approved fixture to compare both optical channels and verify blanking on disconnect.
5. Measure acoustic leakage, peak load and temperature before selecting a battery or releasing a board.

[Open component decisions and references](../engineering/Candidates.csv)

# Panto E0  /  Camera-free electronics bench

31 December 2026 · Experimental software · No production parts selected

## First session, no purchase

1. Extract the ZIP and open Start.html on a computer. Preview HELLO PANTO. Pick a sample or enter 1–19 printable ASCII characters. Switch display formats and save a test PNG. Both previews should match. The format switch changes pixel count only. It does not simulate optical alignment, brightness or field of view.
2. Pair a headset you already own with the intended phone. Play music, take a call, end it and check music resumes. Then try a voice assistant and verify which microphone it used. Record failures in Bench_log.csv. A phone using its own microphone does not establish headset input.
3. Review ../Requests/JBD_request.txt. This is a technical checklist. Ask for a matched pair and access to the embedded interface before committing to a kit. Keep the full electrical and mechanical design private.

This is the design target: two green projectors with matched waveguides, two open-ear speakers and microphones, music, calls, AI voice, notifications, live captions and translation through the paired phone. Cloud assistance is opt-in. There is no camera. No cloud calls, real notifications, transcription, audio processing or projector drivers are in this package.

## Optional first hardware test

Use a spare USB-powered ESP32-S3 development board that already has a compatible MicroPython build with the bluetooth module. This is a disposable bench role. No battery, optical module, speaker, external wiring or H7 board is needed. Do not flash a board containing important firmware. If a compatible board is unavailable, do the first session above first.

On an isolated bench, use Python 3 and mpremote on a computer. Open a terminal in this directory. Install mpremote in a virtual environment if needed. Confirm the board serial port, then run the script from RAM. Replace COM7 with the port of your test board.

    python -m pip install mpremote
    mpremote connect list
    mpremote connect COM7 run firmware/panto.py

Keep the terminal open. The script runs until interrupted with Ctrl-C. If the board is not advertising, check the terminal for a firmware or bluetooth import error. Check the USB data cable and port. A power-only USB cable cannot carry serial data.

Use only fabricated messages. This bench peripheral has no authentication or encryption. Nearby devices can interact with it. The serial monitor shows test text. Do not use personal, medical or work data. Use one client at a time.

### Method A · Phone

Use Nordic nRF Connect for Mobile. Scan for Panto-E0. Connect and find the service and characteristics below. Write HELLO PANTO as plain text with response, or write the hex bytes 48 45 4C 4C 4F 20 50 41 4E 54 4F. Read the status characteristic within ten seconds. Expect +HELLO PANTO. Check serial output for matching L and R. Read again after eleven seconds and expect EMPTY. Try a different message, then disconnect. Reconnect and check for EMPTY.

### Method B · Computer

Use a browser that supports Web Bluetooth and the optional section of Start.html. If local files cannot access Web Bluetooth, run the command below in this directory and open http://127.0.0.1:8080/Start.html on the same machine. Stop the local server with Ctrl-C when done.

    python -m http.server 8080 --bind 127.0.0.1

Disconnect the phone BLE test client first. Connect to your own Panto-E0 and choose Send and check. Use a new string each time. A repeated value could match a previous write. Browser support varies. Use Method A if the browser cannot connect.

### E0 custom bench service

| Endpoint | UUID | Semantics |
|---|---|---|
| Service | 5c8d1020-3453-4c52-b813-a927a5210bc1 | Panto-E0 |
| Input | 5c8d1021-3453-4c52-b813-a927a5210bc1 | Write with response. 1–19 printable ASCII bytes with at least one non-space character. |
| Status | 5c8d1022-3453-4c52-b813-a927a5210bc1 | Read + followed by the message, ERR for rejected input, EMPTY after timeout or disconnect. |

Both logical eye buffers are on one board. An echo cannot prove display output, separate receiver synchronization, optical quality or phone compatibility. This is a fresh, incompatible protocol separate from H7. Production captions will require character encoding or bitmaps, message sequencing, secure pairing and consent, reconnection and accessibility tests.

## Engineering decisions

| Subsystem | First proof | Decision before custom PCB |
|---|---|---|
| Phone | Simulate a caption and test audio routing on the real phone | Choose target phone and confirm notification permissions, language coverage, offline handling and microphone route during media changes. Calls have priority. Do not assume transcription of call audio. |
| Audio | Start with a headset. A later candidate is a BM83 evaluation board with confirmed A2DP sink and HFP hands-free firmware | Prove microphone pickup, echo cancellation, audio switching and simultaneous BLE messaging. Select drivers, matching amplifiers and acoustic cavities together. A headset test does not validate open-ear acoustics. |
| Control | ESP32-S3 over BLE is an optional text receiver only | ESP32-S3 lacks Bluetooth Classic. It alone does not supply the planned conventional music and call profiles. Test separate control and audio paths first. Decide whether to combine them after measured coexistence, antenna and power tests. |
| Optics | Compare Mini II at 640 × 480 and Mini III at 500 × 380. Try one vendor-controlled channel, then a supported matched pair | Confirm field of view, mechanical fit, partial updates, refresh, bandwidth and timing. If QSPI window writes work, evaluate a suitable MCU. If continuous MIPI is required, use a compatible host or bridge. No raw pinout is assumed. |
| Power | Use manufacturer-supported bench supplies or USB development kits only | Measure input power per mode and rail peaks, inrush and heat. Choose protected cells, charger, temperature sensing and shutdown architecture after the load is known. Do not connect bare projector or battery leads. |
| Frame | Preserve slim round front, no rear pods as the design intent | Fit real parts, sensor ports, optics, seals and flexes, then check both folding orders, equal-angle collision, strain, balance, service and weight. No weight or runtime guarantee. |

## Why the projector interface matters

At 640 × 480 a one-bit bitmap occupies 38,400 bytes. An 8-bit image needs 307,200 bytes. At 500 × 380 the same calculations give 23,750 and 190,000 bytes. Two independent 8-bit 640 × 480 transfers at 30 full frames per second would require 147.46 Mbit/s before overhead across both channels. That is only an illustrative case. The actual sample format, refresh and ability to retain or mirror an image come from the vendor. A short BLE message can be drawn locally, provided the selected controller and projector can support the resulting pixel transfer.

## Measuring power and readiness

Use Power_log.csv at a single common input boundary for the glasses electronics. Exclude phone power and separately record development-board overhead. Treat each row as an exclusive use mode, including all loads active in that mode. Measure repeated cycles before deriving average power. Do not use typical projector figures as peaks. Daily energy in mWh equals the sum of average input mW times minutes divided by 60. Choose target usage and runtime before sizing the pack. A normal desk test cannot establish comfort or optical safety. Restrict early optical work to approved vendor fixtures and instructions.

## Reproduce the offline checks

    python -B checks/test_peripheral.py
    node checks/test_preview.cjs

The shipped checks/results.txt records host-side Python and Node tests with mocked Bluetooth, DOM and canvas. No browser screenshot, real phone, radio, optical kit, projected image, physical PCB or audio hardware was validated.

## Manufacturer references

- JBD optical kit with waveguide, Windows host and USB adapter — https://www.jb-display.com/product_des/13.html
- Mini II — https://www.jb-display.com/product_des/5.html
- Mini III — https://www.jb-display.com/product_des/19.html
- JBD contact — https://www.jb-display.com/contact.html
- Microchip audio development board DM164152 — https://www.microchip.com/en-us/development-tool/DM164152
- BM83 firmware profiles — https://onlinedocs.microchip.com/oxy/GUID-414904F5-364E-4377-B959-9226AD29D6A9-en-US-8/GUID-90AB7782-7237-42CB-802D-B4DB2B9C5608.html
- Espressif radio capabilities — https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/bt-architecture/overview.html
- MicroPython board information — https://micropython.org/download/ESP32_GENERIC_S3/
- MicroPython Bluetooth API — https://docs.micropython.org/en/latest/library/bluetooth.html
- mpremote commands — https://docs.micropython.org/en/latest/reference/mpremote.html
- Nordic mobile app — https://www.nordicsemi.com/Products/Development-tools/nRF-Connect-for-mobile
- Web Bluetooth platform limitations — https://developer.mozilla.org/en-US/docs/Web/API/Bluetooth/requestDevice

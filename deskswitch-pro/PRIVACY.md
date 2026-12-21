# Privacy Policy — DeskSwitch Pro

**Effective Date:** December 2026  
**Publisher:** PRGROW

DeskSwitch Pro runs 100% locally on your Windows PC.

## Data Collection
DeskSwitch Pro **does not collect, store, transmit, sell, or share any personal data, screen contents, display hardware IDs, or usage telemetry**.

- **Local DDC/CI Control:** DeskSwitch Pro communicates solely with your locally attached physical monitors via Windows' native `dxva2.dll` DDC/CI APIs to read/set brightness (VCP `0x10`), switch monitor inputs (VCP `0x60`), and send DPMS standby commands (VCP `0xD6`). DeskSwitch Pro never captures screenshots or screen video.
- **Zero Network Calls:** DeskSwitch Pro makes zero outbound internet requests (only the local WebSocket link to Elgato Stream Deck on `127.0.0.1`).

## Support
https://github.com/PRGROW/prgrow-marketplace-docs/issues

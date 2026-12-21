# Privacy Policy — MixDeck Pro

**Effective Date:** December 2026  
**Publisher:** PRGROW

MixDeck Pro runs 100% locally on your Windows PC.

## Data Collection
MixDeck Pro **does not collect, store, transmit, sell, or share any personal data, audio streams, application history, or usage telemetry**.

- **Local Audio Control:** MixDeck Pro interacts solely with Windows' local Core Audio API (`IAudioSessionManager2`, `ISimpleAudioVolume`, `IAudioEndpointVolume`, and `IPolicyConfig`) to adjust per-application volume, mute state, and default audio output on your computer. MixDeck Pro never records or captures audio.
- **Foreground Process Name:** MixDeck Pro reads the executable name of the active foreground window strictly in memory to drive the Active-App Auto-Volume action. Process names never leave your device.
- **Zero Network Calls:** MixDeck Pro makes zero outbound internet requests (only the local WebSocket link to Elgato Stream Deck on `127.0.0.1`).

## Support
https://github.com/PRGROW/prgrow-marketplace-docs/issues

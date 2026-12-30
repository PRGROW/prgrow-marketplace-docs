#!/usr/bin/env python3
"""Generate the complete SEO-optimized SlateDesk by PRGROW GitHub Pages site in docs/.

Publishes 25 public tools (strictly excluding internal PRG ParcelSheet):
  - 14 Windows 11 Microsoft Store apps (with icons, hero visuals, Schema.org SoftwareApplication + FAQPage JSON-LD)
  - 5 Cross-Browser Extensions (with live Chrome, Edge, and Firefox install buttons)
  - 6 Elgato Stream Deck Plugins (2 Free GitHub + 4 Pro)
  - Homepage with instant search, category filter, and Offline Alternative SEO comparison grid
  - sitemap.xml & robots.txt for immediate Google Search Console & Bing Webmaster indexing
"""
from datetime import date
import html
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

REPO_ROOT = Path(__file__).resolve().parent
DOCS_DIR = REPO_ROOT / "docs"
MEDIA_DIR = DOCS_DIR / "media"
SCRATCH_DIR = REPO_ROOT.parent
BASE_URL = "https://prgrow.github.io/prgrow-marketplace-docs"
TODAY = date.today().isoformat()

WINDOWS_APPS = [
    {
        "slug": "offlinepdf",
        "name": "OfflinePDF",
        "subtitle": "Merge & Split PDF",
        "store_id": "9P0R8L41L504",
        "price": "5.99",
        "accent": "#f43f5e",
        "alt_to": "iLovePDF / Smallpdf",
        "seo_title": "OfflinePDF — Merge & Split PDF Offline on Windows 11 (Zero Cloud)",
        "meta_desc": "Merge, split, extract pages, rotate PDFs, and scrub Author metadata 100% offline on Windows 11. Zero cloud uploads, zero file size limits, 7-day free trial.",
        "lead": "Merge, reorder, split page ranges, burst single pages, rotate, and scrub hidden metadata from PDFs 100% locally — never upload sensitive contracts or tax forms to random websites.",
        "bullets": [
            "Drag and drop unlimited PDFs into the <strong>Merge Queue</strong>, reorder freely, and pick per-file page ranges (<code>1-3, 5, 8-end</code>) or rotations.",
            "Switch to <strong>Split / Extract Pages</strong> to extract exact ranges (<code>1-3, 5, odd, even</code>) or burst every page into individual single-page PDFs in 1 click.",
            "Leave <strong>Strip Metadata</strong> enabled to wipe Author, Title, Creator, Producer, and XMP history from output PDFs while keeping original files untouched.",
            "Native PDF 1.4–2.0 engine supporting compressed object streams and cross-reference streams — 100% offline with zero network calls.",
        ],
        "faqs": [
            ("Does OfflinePDF upload my documents to any server?", "No. OfflinePDF runs 100% locally on your Windows 11 PC and makes zero network requests. Your tax forms, legal contracts, and client PDFs never leave your hard drive."),
            ("What PDF page ranges are supported when splitting?", "You can enter individual pages, ranges, reversed ranges, open-ended ranges, or keywords — for example <code>1-3, 5, 8-end</code>, <code>odd</code>, or <code>even</code> — or burst every page into separate files."),
            ("Does it modify my original source PDFs?", "Never. OfflinePDF always writes merged, split, rotated, or scrubbed output to a brand-new PDF file or folder you select."),
        ],
        "related": ["quickrename", "dropconvert", "redactshot"],
    },
    {
        "slug": "quickrename",
        "name": "QuickRename",
        "subtitle": "Batch File Renamer",
        "store_id": "9P46XQTW2V15",
        "price": "4.99",
        "accent": "#10b981",
        "alt_to": "Bulk Rename Utility",
        "seo_title": "QuickRename — Batch File Renamer with Live Preview & 1-Click Undo (Windows 11)",
        "meta_desc": "Batch rename hundreds of photos, invoices, and files offline on Windows 11 with live before/after preview, Regex Find & Replace, numbering, and 1-click Undo.",
        "lead": "Rename hundreds of photos, invoices, PDFs, or downloads in seconds with live before-and-after preview, Regex Find & Replace, smart padded numbering, collision guard, and 1-click Undo.",
        "bullets": [
            "Drag and drop files or folders (with optional subfolder recursion) to inspect every new filename in the live <strong>Before &rarr; After Preview</strong> before touching disk.",
            "Compose rules cleanly: <strong>Find &amp; Replace</strong> (plain text or full <strong>Regex</strong>), custom <strong>Prefix/Suffix</strong>, padded numbering (<code>001, 002</code>), modified date stamps (<code>YYYY-MM-DD</code>), case cleanup, and extension swaps.",
            "Built-in <strong>Collision Guard</strong> flags duplicate names and invalid characters instantly, and a safe <strong>two-phase NTFS rename</strong> prevents swap overwrites.",
            "Click <strong>Undo Last Batch</strong> anytime to restore the entire rename operation in one click.",
        ],
        "faqs": [
            ("Can I undo a batch rename if I make a mistake?", "Yes. QuickRename saves a local rename manifest for your last batch so clicking <strong>1-Click Undo</strong> restores every file back to its original filename."),
            ("Does QuickRename handle overlapping renames like swapping file1 and file2?", "Yes. QuickRename uses a collision-safe two-phase rename via temporary staging names so overlapping filename swaps never fail or overwrite data."),
            ("Does it support Regular Expressions (Regex)?", "Yes. Toggle Regex mode in Find &amp; Replace to use full .NET regular expressions and capture groups like <code>$1</code> with real-time preview."),
        ],
        "related": ["offlinepdf", "dropconvert", "colordrop"],
    },
    {
        "slug": "focusdim",
        "name": "FocusDim",
        "subtitle": "OLED Dimmer",
        "store_id": "9NGST8HSHSNR",
        "price": "4.99",
        "accent": "#38bdf8",
        "alt_to": "Monitorian / OLED Burn-In",
        "seo_title": "FocusDim — Dim Inactive Monitors & OLED Burn-In Protection for Windows 11",
        "meta_desc": "Automatically dim inactive Windows 11 monitors so your active screen pops, trigger pure-black OLED blackout with Ctrl+Alt+B, and hide desktop icons in 1 click.",
        "lead": "Automatically dim inactive Windows 11 monitors so your active screen pops, protect OLED panels with instant pure-black blackout, and hide desktop icons in 1 click.",
        "bullets": [
            "Click the <strong>FocusDim</strong> tray icon to dial in your inactive-monitor dim percentage (<code>15%</code> to <code>95%</code>) or tap quick presets.",
            "Press <code>Ctrl+Alt+D</code> anywhere to toggle Focus Dim on/off, or press <code>Ctrl+Alt+B</code> for instant pure-black <strong>OLED Blackout</strong> on side monitors.",
            "Enable <strong>Auto OLED Blackout after idle</strong> (3&ndash;30 min) for hands-free burn-in protection, and click <strong>Hide Desktop Icons</strong> for a clean black OLED desktop.",
            "Works on every monitor — no DDC/CI hardware dependency, zero GPU overhead, 100% offline.",
        ],
        "faqs": [
            ("Does FocusDim protect OLED monitors from burn-in?", "Yes. On OLED panels, pure black pixels turn off completely. FocusDim's instant OLED Blackout hotkey (<code>Ctrl+Alt+B</code>) and idle blackout timer turn inactive side displays true black while you work or game."),
            ("Does FocusDim require DDC/CI support on my monitors?", "No. FocusDim uses lightweight click-through native Windows overlays, so it works reliably on OLED TVs, laptops, DisplayLink docks, and gaming monitors where DDC/CI fails."),
            ("Does it steal focus from full-screen games?", "No. All dimming overlays are strictly click-through and non-focusable so games and work apps stay uninterrupted."),
        ],
        "related": ["stayawake", "deskswitch", "snapdesk"],
    },
    {
        "slug": "miclock",
        "name": "MicLock",
        "subtitle": "Mic Volume Lock",
        "store_id": "9MTL9VGGFCB4",
        "price": "4.99",
        "accent": "#38bdf8",
        "alt_to": "Equalizer APO (Anti-AGC)",
        "seo_title": "MicLock — Lock Windows 11 Microphone Volume & Stop Auto Gain Drift (AGC)",
        "meta_desc": "Stop Discord, Teams, Zoom, Chrome, and games from changing your Windows 11 microphone volume. Lock mic gain under 260ms and pin your default mic & speaker.",
        "lead": "Stop video call apps, browsers, and games from hijacking your Windows 11 microphone volume — snaps automatic gain drift back in under 260ms and pins your default mic & speaker.",
        "bullets": [
            "Lock one specific microphone or <strong>ALL active microphones</strong> at your exact percentage (<code>1%&ndash;100%</code>) with a live counter showing blocked AGC hijacks.",
            "Pin your preferred <strong>Default Microphone &amp; Speaker</strong> so plugging in an HDMI monitor, controller, or Bluetooth headset never steals Windows audio.",
            "If you unplug a pinned USB mic or headset, MicLock pauses cleanly and re-pins it automatically the instant you reconnect it.",
            "Press <code>Ctrl+Alt+L</code> anytime to pause or resume locking — never fights hardware mute buttons or Stream Deck mute plugins.",
        ],
        "faqs": [
            ("How does MicLock stop Discord, Teams, or games from lowering my mic volume?", "MicLock monitors Windows Core Audio (WASAPI) endpoint volume locally and snaps any unauthorized automatic gain adjustment back to your locked percentage in under 260ms."),
            ("Does MicLock install virtual audio drivers?", "No. MicLock uses native Windows Core Audio APIs directly — zero virtual cables, zero audio latency, and zero admin privileges required."),
            ("Will MicLock interfere with my mute button or Push-to-Talk?", "No. MicLock only guards the gain level percentage and default device selection; hardware and software mute states remain untouched."),
        ],
        "related": ["callguard", "mixtray", "calldeck"],
    },
    {
        "slug": "stayawake",
        "name": "StayAwake",
        "subtitle": "Keep Screen Awake",
        "store_id": "9P8Q2PK06VT6",
        "price": "3.99",
        "accent": "#f59e0b",
        "alt_to": "Caffeine / Mouse Jiggler",
        "seo_title": "StayAwake — Keep Windows 11 Screen & PC Awake Without Mouse Jiggling",
        "meta_desc": "Keep your Windows 11 PC and screen awake with 1-click countdown timers, app-triggered auto-awake, and laptop battery floor safety using native power assertions.",
        "lead": "Keep your Windows 11 screen and PC awake cleanly with 1-click countdown timers, app-triggered auto-awake, and laptop battery safety — zero fake mouse jiggling.",
        "bullets": [
            "Tap <strong>1-Click Countdown Timers</strong> (<code>15m</code>, <code>30m</code>, <code>1h</code>, <code>2h</code>, <code>4h</code>, or <code>Indefinite</code>) — Windows sleep automatically resumes when the timer ends.",
            "Configure <strong>App-Triggered Auto-Awake</strong> so your PC stays awake automatically whenever chosen apps (OBS, HandBrake, Blender, Steam, backups, meetings) are running.",
            "Switch between <strong>Keep Display &amp; PC Awake</strong> (for presentations/dashboards) or <strong>PC Awake Only</strong> (lets your monitor turn off while overnight downloads finish).",
            "Built-in <strong>Laptop Battery Floor Guard</strong> automatically pauses below your chosen battery threshold (e.g. 20%), plus global <code>Ctrl+Alt+A</code> toggle.",
        ],
        "faqs": [
            ("Does StayAwake simulate mouse movement or keystrokes?", "No. StayAwake uses official native Windows power assertions (<code>SetThreadExecutionState</code>), so it never interferes with typing, full-screen games, or remote desktop sessions."),
            ("Can my monitor still turn off while downloads finish?", "Yes. Toggle Display-On off to keep the system awake for overnight renders, backups, or downloads while allowing your monitor to sleep normally."),
            ("Will it drain my laptop battery dead?", "No. Enable the Laptop Battery Floor Guard to automatically pause StayAwake if battery power drops below your selected threshold."),
        ],
        "related": ["focusdim", "capsglow", "vitalsbar"],
    },
    {
        "slug": "colordrop",
        "name": "ColorDrop",
        "subtitle": "Screen Color Picker",
        "store_id": "9N6C1G5SQTTZ",
        "price": "3.99",
        "accent": "#38bdf8",
        "alt_to": "Instant Eyedropper / ColorZilla",
        "seo_title": "ColorDrop — Windows 11 Screen Color Picker, Pixel Loupe & WCAG Contrast Checker",
        "meta_desc": "Sample any screen pixel on Windows 11 with a zoomed 13x13 loupe, Ctrl+Alt+C hotkey, auto-copy HEX/RGB/HSL/CSS, shade palette, and WCAG 2.1 contrast checker.",
        "lead": "Sample any pixel on any monitor in under a second with a zoomed 13×13 pixel loupe, global Ctrl+Alt+C hotkey, instant HEX/RGB/HSL/CSS copy, auto shade palette, and WCAG 2.1 contrast checker.",
        "bullets": [
            "Press <code>Ctrl+Alt+C</code> anywhere to freeze your virtual desktop and aim pixel-by-pixel with a crisp <strong>13&times;13 magnified loupe</strong> and 1px arrow-key nudging.",
            "Automatically copies picked colors to your clipboard in <strong>HEX</strong> (<code>#38BDF8</code>), <strong>RGB</strong>, <strong>HSL</strong>, or <strong>CSS Variable</strong> format.",
            "Every picked color generates <strong>6 automatic tints, shades &amp; complement swatches</strong> plus saves to a persistent <strong>32-color tray history</strong>.",
            "Built-in <strong>WCAG 2.1 Contrast Checker</strong> tests Foreground vs. Background pairs with live contrast ratio and AA/AAA Normal &amp; Large badges.",
        ],
        "faqs": [
            ("Does ColorDrop work across multiple monitors with different DPI scaling?", "Yes. ColorDrop captures physical virtual-desktop pixel bounds across all monitors so your picked pixel matches the exact color under the crosshair."),
            ("Can I capture colors from hover menus or playing videos?", "Yes. Activating ColorDrop freezes the desktop frame immediately so hover tooltips, dropdown menus, and video frames stay still while you pick."),
            ("Are any screenshots saved to disk or uploaded?", "Never. Temporary capture bitmaps live strictly in RAM during picking and are discarded immediately when you click or press Esc."),
        ],
        "related": ["dropconvert", "redactshot", "quickrename"],
    },
    {
        "slug": "capsglow",
        "name": "CapsGlow",
        "subtitle": "Caps Lock Indicator",
        "store_id": "9MSP9GWLVH20",
        "price": "3.99",
        "accent": "#a78bfa",
        "alt_to": "TrayStatus",
        "seo_title": "CapsGlow — On-Screen Caps Lock, Num Lock & Keyboard Layout Indicator (Windows 11)",
        "meta_desc": "Hookless click-through Windows 11 on-screen indicator pill for Caps Lock, Num Lock, Scroll Lock, and keyboard language switches — built for 60%/65% keyboards.",
        "lead": "Crisp dark-glass, click-through Windows 11 on-screen indicator pill for Caps Lock, Num Lock, Scroll Lock, and keyboard layout switches — built for 60%/65% keyboards and LED-less laptops.",
        "bullets": [
            "Shows an instant non-focus-stealing OSD pill whenever <strong>Caps Lock</strong>, <strong>Num Lock</strong>, <strong>Scroll Lock</strong>, or your active <strong>Keyboard Language/Layout</strong> changes.",
            "Turn on the optional <strong>Persistent Caps Lock Warning Badge</strong> to keep a subtle glowing reminder visible until Caps Lock is turned off.",
            "Customize 6 screen positions, fade timing (<code>1s&ndash;4s</code>), optional soft chime, and dynamic violet/slate taskbar tray badge.",
            "<strong>100% hookless &amp; private:</strong> reads toggle state via standard Windows APIs with zero keyboard hooks and zero keystroke logging.",
        ],
        "faqs": [
            ("Does CapsGlow use a global keyboard hook or log keystrokes?", "No. CapsGlow is completely hookless — it polls only standard read-only toggle-key states (Caps, Num, Scroll) and active layout ID without ever reading typed characters."),
            ("Will the on-screen pill minimize or interrupt full-screen games?", "No. The dark-glass OSD window uses click-through, non-activating Windows styles so it never steals cursor or keyboard focus."),
            ("Does it alert me if I accidentally press Win+Space or Alt+Shift?", "Yes. Whenever Windows switches your active keyboard language or input layout, CapsGlow flashes the new layout name immediately."),
        ],
        "related": ["stayawake", "clipvault", "focusdim"],
    },
    {
        "slug": "dropconvert",
        "name": "DropConvert",
        "subtitle": "Image Converter",
        "store_id": "9P568DTZVN44",
        "price": "4.99",
        "accent": "#34d399",
        "alt_to": "XnConvert / CloudConvert",
        "seo_title": "DropConvert — Offline Batch Image Converter (HEIC, WebP, PNG, JPG, ICO) for Windows 11",
        "meta_desc": "Offline drag-and-drop Windows 11 batch image converter for HEIC, WebP, PNG, JPG, GIF, and TIFF with smart resize presets and EXIF/GPS metadata stripping.",
        "lead": "Offline drag-and-drop Windows 11 batch image converter (HEIC/WebP/PNG/JPG/GIF/TIFF &rarr; PNG/JPG/ICO/BMP/TIFF) with smart resize presets and automatic EXIF/GPS privacy stripping.",
        "bullets": [
            "Drop single images, dozens of iPhone <code>.heic</code> photos, or entire folders into <strong>DropConvert</strong> for instant multi-threaded local conversion.",
            "Export to crisp <strong>PNG</strong>, quality-tuned <strong>JPG</strong>, multi-size <strong>Windows ICO</strong>, <strong>BMP</strong>, or <strong>TIFF</strong>.",
            "Apply 1-click <strong>Smart Resize Presets</strong> (1920px, 1280px, 50%, or custom max edge) and strip private <strong>EXIF camera &amp; GPS location metadata</strong> automatically.",
            "100% offline local processing — zero file-size caps, zero cloud upload queues.",
        ],
        "faqs": [
            ("Can DropConvert convert iPhone HEIC photos to JPG or PNG offline?", "Yes. DropConvert decodes HEIC, WebP, PNG, JPG, GIF, BMP, and TIFF locally using Windows Imaging Component codecs without uploading your photos anywhere."),
            ("Does DropConvert remove GPS location tags from photos?", "Yes. Keep Strip EXIF/GPS enabled to remove GPS coordinates, camera serials, and timestamps from every converted image."),
        ],
        "related": ["quickrename", "offlinepdf", "colordrop"],
    },
    {
        "slug": "clipvault",
        "name": "ClipVault",
        "subtitle": "Smart Clipboard",
        "store_id": "9PL4HBX3N2DS",
        "price": "4.99",
        "accent": "#60a5fa",
        "alt_to": "Ditto Clipboard Manager",
        "seo_title": "ClipVault — Persistent Offline Windows 11 Clipboard History Manager",
        "meta_desc": "Searchable Windows 11 clipboard history manager that survives reboots, with pinned snippet vault, 1-click Plain-Text Paste, and Privacy Pause mode.",
        "lead": "Persistent searchable Windows 11 clipboard history manager that survives reboots, with a pinned snippet vault, instant Plain-Text Paste, and 1-click Privacy Pause mode.",
        "bullets": [
            "Press your global hotkey anytime to search across hundreds of saved clipboard text clips and paste cleanly into any app.",
            "<strong>Survives Reboots:</strong> Your clipboard history and pinned reusable snippets stay saved locally on your PC — never wiped on restart.",
            "<strong>1-Click Plain-Text Paste:</strong> Strips ugly web fonts, colors, and HTML styling automatically before pasting into emails or documents.",
            "Toggle <strong>Privacy Pause</strong> when copying passwords or sensitive tokens so they are never recorded.",
        ],
        "faqs": [
            ("Does ClipVault sync my clipboard to the cloud?", "No. Unlike cloud clipboard sync tools, ClipVault stores everything strictly locally on your machine with zero network requests."),
            ("How do I stop ClipVault from capturing passwords?", "Toggle Privacy Pause from the tray flyout (or hotkey) before copying credentials — capture pauses immediately until you resume."),
        ],
        "related": ["clipreply", "capsglow", "quickrename"],
    },
    {
        "slug": "snapdesk",
        "name": "SnapDesk",
        "subtitle": "Window Layouts",
        "store_id": "9PL528BFP8P8",
        "price": "5.99",
        "accent": "#38bdf8",
        "alt_to": "FancyZones / DisplayFusion",
        "seo_title": "SnapDesk — Multi-Monitor Window Layout Saver & Restorer for Windows 11",
        "meta_desc": "Save and restore multi-monitor Windows 11 window layouts in 1 click with global hotkeys, 8 Quick-Snap zones, and automatic monitor-wake window recovery.",
        "lead": "1-click multi-monitor Windows 11 workspace saver &amp; restorer with global hotkeys, 8 Quick-Snap zones, and automatic recovery when DisplayPort monitors wake from sleep.",
        "bullets": [
            "Capture your exact multi-monitor desktop layout (browser, IDE, chat, spreadsheets) into named presets like <strong>Work</strong>, <strong>Research</strong>, or <strong>Trading</strong>.",
            "Restore every window's exact monitor, coordinates, and size in 1 click or via global hotkeys.",
            "Fixes the classic Windows DisplayPort wake scramble automatically when monitors reconnect.",
            "Includes <strong>8 Quick-Snap Zones</strong> for rapid half, third, and quadrant window tiling.",
        ],
        "faqs": [
            ("Does SnapDesk fix windows scrambling to Monitor 1 after sleep?", "Yes. Save your preferred workspace once, and SnapDesk restores all windows back to their exact monitors and positions in 1 click or automatically after display wake."),
            ("Does it work with mixed DPI monitors (e.g. 4K + 1440p)?", "Yes. SnapDesk is Per-Monitor V2 DPI aware so layouts stay accurate across mixed-resolution setups."),
        ],
        "related": ["deskswitch", "focusdim", "vitalsbar"],
    },
    {
        "slug": "vitalsbar",
        "name": "VitalsBar",
        "subtitle": "PC Telemetry",
        "store_id": "9P9H8KMMK42D",
        "price": "4.99",
        "accent": "#22c55e",
        "alt_to": "MSI Afterburner / HWiNFO Overlay",
        "seo_title": "VitalsBar — Floating Windows 11 PC Telemetry, GPU, Jitter & Packet Loss HUD",
        "meta_desc": "Featherweight floating CPU, NVIDIA/AMD/Intel GPU, RAM, Wi-Fi, ping/jitter/packet loss & top-process HUD for Windows 11 with OLED Black theme and CSV logging — zero HWiNFO.",
        "lead": "Featherweight floating PC telemetry &amp; game ping HUD with universal NVIDIA/AMD/Intel GPU support, Top 3 CPU/RAM culprits, Jitter &amp; Packet Loss diagnostics, OLED Black theme, global hotkeys, and 1-click CSV logging — zero HWiNFO required.",
        "bullets": [
            "<strong>Universal GPU &amp; Hardware Telemetry:</strong> Live CPU, RAM, Disk, Battery/Uptime, universal <strong>AMD &amp; Intel DXGI GPU Load/VRAM</strong>, plus <strong>NVIDIA NVML Temp, Power (W), Fan % &amp; Clock MHz</strong>.",
            "<strong>Pro Network &amp; Ping Diagnostics:</strong> Tracks live Ping, rolling <strong>Jitter (ms)</strong>, <strong>Packet Loss %</strong>, <strong>Wi-Fi Signal Strength %</strong>, and 1-click <strong>Router vs. Internet</strong> presets (<code>1.1.1.1</code> / <code>8.8.8.8</code> / auto-detected local gateway).",
            "<strong>Top 3 CPU &amp; RAM Culprits:</strong> Spot which apps are spiking your PC instantly without opening Task Manager, plus a 1-click Task Manager launcher.",
            "<strong>Built for Daily Use &amp; Gaming:</strong> Global hotkeys (<code>Ctrl+Alt+V</code> Show/Hide, <code>Ctrl+Alt+Shift+V</code> Click-Through Overlay), Launch at Startup, customizable pill chips, <strong>Dark Glass / Pure OLED Black / Minimal</strong> themes, multi-monitor corner snapping, editable alert thresholds (toast &amp; chime), and 1-click local <strong>CSV session logging</strong>.",
        ],
        "faqs": [
            ("Does VitalsBar support AMD and Intel GPUs as well as NVIDIA?", "Yes. VitalsBar v1.1 uses native Windows DXGI and GPU Performance Counters to monitor GPU load and VRAM on AMD Radeon, Intel Arc/iGPU, and NVIDIA GPUs — and layers NVIDIA NVML on top for temperature, wattage, fan speed, and clock speeds."),
            ("Does VitalsBar require HWiNFO, RivaTuner, or admin privileges?", "No. VitalsBar is a 100% standalone native Windows 11 utility with zero kernel drivers, zero admin prompts, and zero cloud telemetry."),
            ("How do I toggle Click-Through Overlay mode without leaving my game?", "Press <code>Ctrl+Alt+Shift+V</code> anytime to toggle Click-Through Overlay mode on or off, or press <code>Ctrl+Alt+V</code> to hide/show VitalsBar instantly."),
        ],
        "related": ["vitalsdeck-pro", "focusdim", "stayawake"],
    },
    {
        "slug": "deskswitch",
        "name": "DeskSwitch",
        "subtitle": "Monitor Control",
        "store_id": "9NCNRLML69RH",
        "price": "5.99",
        "accent": "#38bdf8",
        "alt_to": "ControlMyMonitor / Twinkle Tray",
        "seo_title": "DeskSwitch — DDC/CI Monitor Input Switcher & Hardware Brightness for Windows 11",
        "meta_desc": "Switch monitor inputs (DisplayPort, HDMI, USB-C) and adjust hardware brightness from your Windows 11 tray with Work/Gaming hotkeys — no fiddling with OSD buttons.",
        "lead": "Native Windows 11 tray DDC/CI monitor input switcher (DisplayPort / HDMI / USB-C), hardware brightness sliders, Capture Current Input, and 1-click Work/Gaming hotkeys.",
        "bullets": [
            "Switch monitors between your work laptop and gaming PC (<strong>DP / HDMI / USB-C</strong>) directly from your tray or hotkey — stop reaching behind your monitor.",
            "Adjust true hardware monitor backlight brightness across multiple DDC/CI monitors simultaneously.",
            "Use <strong>Capture Current Input</strong> to auto-detect vendor-specific VCP input codes without guessing.",
            "Save multi-monitor <strong>Desk Scenes</strong> to flip inputs and brightness across your whole desk at once.",
        ],
        "faqs": [
            ("What if my monitor uses a non-standard input code?", "Click <strong>Capture Current Input</strong> while on that input — DeskSwitch queries the exact VCP 0x60 code reported by your monitor and saves it cleanly."),
            ("Does my monitor need DDC/CI enabled?", "Yes. Make sure DDC/CI is turned ON in your monitor's on-screen settings menu (enabled by default on most modern Dell, LG, ASUS, MSI, and Samsung displays)."),
        ],
        "related": ["deskswitch-pro", "snapdesk", "focusdim"],
    },
    {
        "slug": "mixtray",
        "name": "MixTray",
        "subtitle": "App Audio Mixer",
        "store_id": "9P7XMHKQFT7Q",
        "price": "4.99",
        "accent": "#38bdf8",
        "alt_to": "EarTrumpet",
        "seo_title": "MixTray — Windows 11 System Tray Per-App Audio Mixer & Output Switcher",
        "meta_desc": "Fast native Windows 11 tray per-app volume mixer with active-game volume hotkeys and 1-click Headset to Speakers output switching.",
        "lead": "Native Windows 11 system-tray per-app audio mixer, active-game volume hotkeys, and 1-click Headset &harr; Speakers output switching without digging into Windows Sound Settings.",
        "bullets": [
            "Control individual app volumes (Discord, Spotify, Chrome, Games, Teams) instantly from a clean dark-glass system-tray flyout.",
            "Use global <strong>Active-Window Volume Hotkeys</strong> to turn down a loud game or browser tab without Alt-Tabbing.",
            "Switch between <strong>Headset</strong>, <strong>Speakers</strong>, and <strong>Monitor Audio</strong> in 1 click (updates Console &amp; Communications roles together).",
            "Pure native WASAPI Core Audio — zero virtual audio cables, zero latency.",
        ],
        "faqs": [
            ("Does MixTray require VoiceMeeter or virtual audio cables?", "No. MixTray talks directly to Windows Core Audio (WASAPI) so there is zero audio routing overhead or added latency."),
            ("Can I change the volume of my current full-screen game without Alt-Tabbing?", "Yes. MixTray's global active-app volume hotkeys automatically target whichever window is currently in focus."),
        ],
        "related": ["mixdeck-pro", "miclock", "callguard"],
    },
    {
        "slug": "callguard",
        "name": "CallGuard",
        "subtitle": "Mic Mute & PTT",
        "store_id": "9NP6P936WCJT",
        "price": "3.99",
        "accent": "#f43f5e",
        "alt_to": "MicMute / Mutify",
        "seo_title": "CallGuard — Universal Windows 11 Hardware Mic Mute, Push-to-Talk & ON AIR Pill",
        "meta_desc": "Universal Windows 11 OS hardware microphone mute, global Push-to-Talk, and floating red/green ON AIR indicator across Zoom, Teams, Meet, Webex, Discord & Slack.",
        "lead": "Universal Windows 11 OS hardware mic mute, global Push-to-Talk, and floating red/green ON AIR meeting indicator across Teams, Zoom, Google Meet, Webex, Slack, and Discord.",
        "bullets": [
            "Mutes at the <strong>Windows OS Hardware Audio Endpoint</strong> level — works reliably even when your meeting window is minimized or behind spreadsheets.",
            "Always-visible dark-glass <strong>ON AIR / MUTED</strong> floating pill eliminates the \"am I muted?\" anxiety on live calls.",
            "Supports both <strong>Toggle Mute</strong> and global <strong>Push-to-Talk (PTT)</strong> hotkeys.",
            "100% local native Core Audio — zero call recording, zero browser extensions, zero cloud access.",
        ],
        "faqs": [
            ("Why is OS-level hardware mic mute better than app mute shortcuts?", "App mute shortcuts fail whenever your meeting window isn't focused. CallGuard mutes your actual Windows microphone endpoint so no app can transmit audio while you're muted."),
            ("Does CallGuard record or listen to my microphone audio?", "Never. CallGuard only reads and toggles the OS endpoint mute boolean flag — it never opens an audio capture stream."),
        ],
        "related": ["miclock", "calldeck", "mixtray"],
    },
]

EXTENSIONS = [
    {
        "slug": "tablesnap",
        "name": "TableSnap",
        "subtitle": "Clean Table to Sheets & CSV",
        "price_badge": "FREE + PRO $7.99 LIFETIME",
        "price": "0",
        "pro_price": "7.99",
        "accent": "#34d399",
        "alt_to": "Instant Data Scraper",
        "chrome_url": "https://chromewebstore.google.com/detail/mjjnecmplgdahobjeiflmhmkeaboedim",
        "edge_url": "https://microsoftedge.microsoft.com/addons/detail/lngpicbhehhnalelknpbkhajpnpbaiap",
        "firefox_url": "https://addons.mozilla.org/en-US/firefox/addon/slatedesk-tablesnap/",
        "seo_title": "TableSnap — Copy Web Tables Cleanly to Google Sheets, Excel, CSV & Markdown",
        "meta_desc": "Detect HTML tables and ARIA grids in 1 click, strip messy footnotes & newlines, and copy cleanly into Google Sheets, Excel, CSV, JSON, or Markdown. 100% offline.",
        "lead": "Detect any webpage HTML table or ARIA data grid in 1 click, strip messy footnotes &amp; hidden newlines, and paste cleanly into Google Sheets / Excel or export CSV, JSON &amp; Markdown.",
        "bullets": [
            "Open any webpage with a data table and click <strong>TableSnap</strong> (or press <code>Alt+Shift+S</code>).",
            "Select any detected table from the dropdown — TableSnap highlights it live on the page and previews clean rows &amp; columns.",
            "Click <strong>Copy Clean for Google Sheets / Excel</strong>, or export instant RFC-4180 <strong>CSV</strong>, structured <strong>JSON</strong>, or GitHub <strong>Markdown</strong>.",
            "100% offline Manifest V3 — runs completely inside your browser with zero page data uploaded.",
        ],
        "faqs": [
            ("Does TableSnap send scraped webpage tables to external servers?", "No. TableSnap parses tables strictly inside your local browser tab — zero telemetry and zero cloud scraping servers."),
            ("What does TableSnap Pro ($7.99 one-time) unlock?", "Free includes full table detection and clean clipboard copy; Pro unlocks unlimited multi-table batch exports, JSON/Markdown export formats, and column transforms for life with no subscription."),
        ],
        "related": ["redactshot", "clipreply", "deallens"],
    },
    {
        "slug": "redactshot",
        "name": "RedactShot",
        "subtitle": "Screenshot & Blur Redactor",
        "price_badge": "FREE + PRO $9.99 LIFETIME",
        "price": "0",
        "pro_price": "9.99",
        "accent": "#38bdf8",
        "alt_to": "ShareX / Blur Web PII",
        "chrome_url": "https://chromewebstore.google.com/detail/needgbikkjhooggmlookdkpmppnmjlhj",
        "edge_url": "https://microsoftedge.microsoft.com/addons/detail/nanafelfkomfgkamhocnijaikbllhnkk",
        "firefox_url": "https://addons.mozilla.org/en-US/firefox/addon/slatedesk-redactshot/",
        "seo_title": "RedactShot — Offline Screenshot & Auto-Blur PII Redactor (Chrome, Edge, Firefox)",
        "meta_desc": "Capture browser tabs and automatically blur emails, dollar figures, phone numbers, and API keys locally before sharing screenshots. 100% offline MV3 extension.",
        "lead": "1-click browser tab screenshot with instant local auto-blur for emails, dollar figures, phone numbers &amp; API keys, plus drag-to-pixelate and solid redaction bars.",
        "bullets": [
            "Capture the active tab locally in 1 click — zero cloud screenshot links.",
            "Run <strong>Auto-Detect PII</strong> to blur emails, phone numbers, dollar totals, and API tokens automatically before pasting into Slack, email, or tickets.",
            "Drag custom <strong>Blur</strong>, <strong>Pixelate</strong>, or <strong>Solid Black Redaction</strong> boxes over any area and copy or save crisp PNG instantly.",
            "100% offline browser canvas processing — sensitive screenshots never leave your device.",
        ],
        "faqs": [
            ("Can blurred text in RedactShot be reversed?", "For maximum security on sensitive client data, RedactShot supports both strong irreversible pixelation and solid opaque redaction bars baked flat into the exported PNG."),
            ("Are captured screenshots uploaded to any hosting service?", "Never. RedactShot operates 100% locally inside your browser and outputs straight to your clipboard or local Downloads folder."),
        ],
        "related": ["tablesnap", "colordrop", "offlinepdf"],
    },
    {
        "slug": "tabvault",
        "name": "TabVault",
        "subtitle": "Offline Tab & Session Manager",
        "price_badge": "FREE + PRO $6.99 LIFETIME",
        "price": "0",
        "pro_price": "6.99",
        "accent": "#a78bfa",
        "alt_to": "OneTab / Workona",
        "chrome_url": "",
        "edge_url": "https://microsoftedge.microsoft.com/addons/detail/ahpenkboegfgnidhaclloeechpaphdap",
        "firefox_url": "https://addons.mozilla.org/en-US/firefox/addon/slatedesk-tabvault/",
        "seo_title": "TabVault — Offline Browser Tab & Session Manager (Edge & Firefox)",
        "meta_desc": "Fuzzy search open tabs across windows, save and restore tab workspaces in 1 click, deduplicate tabs, and keep 30-min crash snapshots 100% offline.",
        "lead": "Instant fuzzy tab search across all windows, 1-click workspace saving &amp; restoring, duplicate tab cleaner, JSON backup, and automatic 30-minute crash snapshots — 100% offline.",
        "bullets": [
            "Search across 100+ open tabs by title or URL in milliseconds and jump directly to the right tab.",
            "Save full browser windows into named <strong>Workspaces</strong> and restore them anytime without needing a cloud account.",
            "Clear duplicate tabs in 1 click and protect your work with automatic <strong>30-minute local crash snapshots</strong> and JSON export/import.",
            "Zero cloud sync servers, zero account login, 100% local storage.",
        ],
        "faqs": [
            ("How is TabVault different from Workona or cloud tab managers?", "TabVault requires no account and never sends your browsing history or open URLs to external servers — every workspace and snapshot stays local with instant JSON backup."),
            ("Where is TabVault available?", "TabVault is live on Microsoft Edge Add-ons and Firefox Add-ons today (Chrome Web Store rollout queued)."),
        ],
        "related": ["clipreply", "tablesnap", "snapdesk"],
    },
    {
        "slug": "clipreply",
        "name": "ClipReply",
        "subtitle": "Offline Text Expander",
        "price_badge": "FREE + PRO $9.99 LIFETIME",
        "price": "0",
        "pro_price": "9.99",
        "accent": "#f59e0b",
        "alt_to": "Text Blaze / Magical",
        "chrome_url": "",
        "edge_url": "https://microsoftedge.microsoft.com/addons/detail/fcldpeagkeakebeoioianfijfnlnfgnn",
        "firefox_url": "https://addons.mozilla.org/en-US/firefox/addon/slatedesk-clipreply/",
        "seo_title": "ClipReply — Offline Browser Text Expander & Snippet Templates (No Cloud)",
        "meta_desc": "Expand short triggers like ;intro or ;followup into full templates with live {{date}} tokens inside Gmail, Slack, and web forms — 100% offline, zero keylogging.",
        "lead": "Type short triggers like <code>;intro</code> or <code>;followup</code> in Gmail, Slack, CRMs, and web forms to expand reusable templates with live <code>{{date}}</code> tokens — zero cloud keylogging.",
        "bullets": [
            "Create instant shortcodes (like <code>;sig</code>, <code>;zoom</code>, <code>;invoice</code>) that expand cleanly inside inputs, textareas, and rich editors.",
            "Use dynamic tokens like <code>{{date}}</code>, <code>{{time}}</code>, and <code>{{clipboard}}</code> for fast, personalized replies.",
            "Export and import your snippet library as portable local JSON anytime.",
            "100% local browser execution — never uploads what you type to third-party servers.",
        ],
        "faqs": [
            ("Why use an offline text expander instead of cloud tools?", "Cloud text expanders monitor typed text on every website and require monthly subscriptions. ClipReply runs 100% locally in your browser with a one-time $9.99 Pro unlock."),
            ("Does ClipReply work in Gmail and Outlook Web?", "Yes. ClipReply supports standard inputs, textareas, and contentEditable editors used by Gmail, Outlook Web, Slack, and support desks."),
        ],
        "related": ["clipvault", "tabvault", "tablesnap"],
    },
    {
        "slug": "deallens",
        "name": "DealLens",
        "subtitle": "Real Estate Deal Calculator",
        "price_badge": "FREE + PRO $14.99 LIFETIME",
        "price": "0",
        "pro_price": "14.99",
        "accent": "#10b981",
        "alt_to": "BiggerPockets Calculator",
        "chrome_url": "",
        "edge_url": "https://microsoftedge.microsoft.com/addons/detail/jmhlpnnfkgecjpkchlmpgiocmgpfnkka",
        "firefox_url": "https://addons.mozilla.org/en-US/firefox/addon/slatedesk-deallens/",
        "seo_title": "DealLens — Real Estate Cash Flow, Cap Rate & DSCR Side-Panel Calculator",
        "meta_desc": "Analyze rental properties directly beside any listing with 1-click price scan, Cash Flow, Cap Rate, Cash-on-Cash ROI, DSCR, side-by-side comparison, and CSV export.",
        "lead": "Side-panel real estate investment analyzer calculating monthly Cash Flow, Cap Rate, Cash-on-Cash ROI &amp; DSCR directly alongside property listings with 1-click scan and CSV/Markdown reports.",
        "bullets": [
            "Open the DealLens panel right next to any real estate listing and click <strong>Scan Listing</strong> to pre-fill price, taxes, beds/baths, and square footage.",
            "Instantly model mortgage P&amp;I, vacancy, maintenance, CapEx, management fees, <strong>Net Cash Flow</strong>, <strong>Cap Rate</strong>, <strong>Cash-on-Cash ROI</strong>, and <strong>DSCR</strong>.",
            "Save deals locally for side-by-side comparison and export clean CSV or Markdown underwriting summaries.",
            "100% local browser storage — no subscriptions, no broker lead capture.",
        ],
        "faqs": [
            ("Does DealLens require a monthly real estate software subscription?", "No. DealLens works offline with full underwriting calculations and offers a single one-time $14.99 Pro upgrade for unlimited saved deals and CSV/Markdown exports."),
            ("Which browsers support DealLens?", "DealLens is live on Microsoft Edge Add-ons and Firefox Add-ons today (Chrome Web Store rollout queued)."),
        ],
        "related": ["tablesnap", "offlinepdf", "redactshot"],
    },
]

STREAMDECK_PLUGINS = [
    {
        "slug": "calldeck",
        "name": "CallDeck",
        "subtitle": "Universal Meeting Mute & PTT",
        "badge": "FREE · OPEN SOURCE · WIN & MACOS",
        "pill_cls": "free",
        "accent": "#22c55e",
        "primary_url": "https://github.com/PRGROW/calldeck/releases/latest",
        "primary_label": "Download CallDeck Free on GitHub →",
        "secondary_url": "https://prgrow.github.io/calldeck/",
        "secondary_label": "Interactive Demo",
        "lead": "Universal Elgato Stream Deck meeting controller with real OS hardware mic mute LED sync across ALL active microphones, Push-to-Talk, Stream Deck + dials &amp; ON AIR timer across 6 call apps.",
        "bullets": [
            "<strong>True Multi-Mic Hardware Mute (v1.2.1):</strong> Mutes all active microphones (or a pinned mic via dropdown) at the OS hardware level — works even when Webex, Teams, Zoom, Meet, Slack, or Discord is minimized.",
            "<strong>Strict-Truth LED Sync:</strong> Key LEDs reflect real microphone mute state so you never think you're muted when you're live.",
            "Includes <strong>Push-to-Talk</strong>, <strong>Camera Toggle</strong>, <strong>Raise Hand</strong>, <strong>Leave Call</strong>, <strong>ON AIR Timer</strong>, and pre-built profiles for XL, MK.2, +, Neo, and Mini.",
            "<strong>Shortcut Conflict Note:</strong> OS Hardware Mic Mute &amp; PTT never use keyboard shortcuts; Camera, Raise Hand, and Leave send each app's native shortcut (e.g., Teams Raise Hand uses <code>Ctrl+Shift+K</code>, which can clash with apps like Evernote global search — remap the conflicting app's global hotkey if needed).",
            "100% free and open source under PRGROW on GitHub — zero background bloat.",
        ],
        "related": ["callguard", "miclock", "mixdeck-pro"],
    },
    {
        "slug": "workspacedeck",
        "name": "WorkspaceDeck",
        "subtitle": "Google Workspace Auto-Switcher",
        "badge": "FREE · OPEN SOURCE · WIN & MACOS",
        "pill_cls": "free",
        "accent": "#22c55e",
        "primary_url": "https://github.com/PRGROW/workspacedeck/releases/latest",
        "primary_label": "Download WorkspaceDeck Free on GitHub →",
        "secondary_url": "https://github.com/PRGROW/workspacedeck",
        "secondary_label": "GitHub Docs",
        "lead": "Zero-extension auto-switching Google Workspace Stream Deck plugin — flips pages automatically across Google Sheets, Docs, Slides, Gmail, Calendar, Drive &amp; Meet.",
        "bullets": [
            "Detects your active Google Workspace browser tab automatically with <strong>zero Chrome extension required</strong>.",
            "Ships with clean dark-glass profiles for Stream Deck XL, MK.2, +, Neo, and Mini (v1.0.3 with unlocked custom icon support).",
            "1-tap shortcuts for Sheets formatting, Docs headings, Gmail triage, Calendar views, and Meet call controls.",
            "100% local &amp; open source — zero Google OAuth permissions required.",
        ],
        "related": ["officedeck-pro", "calldeck", "tablesnap"],
    },
    {
        "slug": "mixdeck-pro",
        "name": "MixDeck Pro",
        "subtitle": "Per-App Windows Audio Mixer",
        "badge": "PRO · STREAM DECK · WINDOWS",
        "pill_cls": "pro",
        "accent": "#38bdf8",
        "lead": "Zero-bloat per-app Windows audio mixer, Active-Window Auto-Volume dial, and 1-tap Headset &harr; Speakers switcher — no Wave Link or VoiceMeeter required.",
        "preserve_existing": True,
    },
    {
        "slug": "deskswitch-pro",
        "name": "DeskSwitch Pro",
        "subtitle": "DDC/CI Monitor Input Switcher",
        "badge": "PRO · STREAM DECK · WINDOWS",
        "pill_cls": "pro",
        "accent": "#38bdf8",
        "lead": "1-tap DDC/CI monitor input switcher (DisplayPort, HDMI, USB-C), Work &harr; Gaming Desk Scenes, Capture Current Input, and brightness dials.",
        "preserve_existing": True,
    },
    {
        "slug": "vitalsdeck-pro",
        "name": "VitalsDeck Pro",
        "subtitle": "PC Telemetry & Ping Gauges",
        "badge": "PRO · STREAM DECK · WINDOWS",
        "pill_cls": "pro",
        "accent": "#38bdf8",
        "lead": "Zero-HWiNFO native Windows PC telemetry &amp; network pulse gauges with live sparklines, NVIDIA NVML GPU temp/load, ping alerts &amp; touchstrip dials.",
        "preserve_existing": True,
    },
    {
        "slug": "officedeck-pro",
        "name": "OfficeDeck Pro",
        "subtitle": "Microsoft 365 & Excel Suite",
        "badge": "PRO · STREAM DECK · WIN & MACOS",
        "pill_cls": "pro",
        "accent": "#38bdf8",
        "lead": "Auto-switching Microsoft 365 &amp; Excel power-user suite across desktop apps and web tabs for Excel, Word, PowerPoint, Outlook &amp; OneNote.",
        "preserve_existing": True,
    },
]

ALTERNATIVES = [
    ("iLovePDF / Smallpdf", "OfflinePDF", "offlinepdf/", "Merge, split, rotate & scrub PDFs 100% locally — zero cloud uploads"),
    ("Bulk Rename Utility", "QuickRename", "quickrename/", "Modern dark-glass batch file renamer with Regex, live preview & 1-Click Undo"),
    ("Monitorian / OLED Burn-In", "FocusDim", "focusdim/", "Auto-dim inactive monitors + instant pure-black OLED blackout hotkey"),
    ("Equalizer APO (Anti-AGC)", "MicLock", "miclock/", "Snap Discord/Teams/game mic gain drift back in <260ms + pin default audio"),
    ("Caffeine / Mouse Jiggler", "StayAwake", "stayawake/", "Native Windows power assertions with countdown timers, app triggers & battery guard"),
    ("Instant Eyedropper / ColorZilla", "ColorDrop", "colordrop/", "Zoomed 13x13 pixel loupe, Ctrl+Alt+C hotkey, auto HEX/RGB/HSL & WCAG contrast"),
    ("TrayStatus", "CapsGlow", "capsglow/", "Hookless click-through Caps/Num/Scroll Lock & keyboard language OSD pill"),
    ("XnConvert / CloudConvert", "DropConvert", "dropconvert/", "Offline HEIC/WebP/PNG/JPG/ICO batch image converter & EXIF/GPS scrubber"),
    ("Ditto Clipboard", "ClipVault", "clipvault/", "Reboot-persistent searchable Windows 11 clipboard history & Plain-Text Paste"),
    ("FancyZones / DisplayFusion", "SnapDesk", "snapdesk/", "1-click multi-monitor layout saver, 8 Quick-Snap zones & DP-wake restore"),
    ("Text Blaze / Magical", "ClipReply", "clipreply/", "100% offline browser text expander with live {{date}} tokens — zero cloud logging"),
    ("OneTab / Workona", "TabVault", "tabvault/", "Offline fuzzy tab search, saved workspaces & 30-min local crash snapshots"),
    ("Instant Data Scraper", "TableSnap", "tablesnap/", "1-click clean HTML/ARIA table copy to Google Sheets, Excel, CSV & Markdown"),
    ("ShareX / Cloud Screenshot Blur", "RedactShot", "redactshot/", "1-click local tab capture with automatic PII blur for emails, phones & API keys"),
]

LOOKUP = {}
for x in WINDOWS_APPS:
    LOOKUP[x["slug"]] = (f"{x['name']} — {x['subtitle']}", f"../{x['slug']}/", f"Windows 11 · ${x['price']} + 7-Day Trial")
for x in EXTENSIONS:
    LOOKUP[x["slug"]] = (f"{x['name']} — {x['subtitle']}", f"../{x['slug']}/", x["price_badge"])
for x in STREAMDECK_PLUGINS:
    LOOKUP[x["slug"]] = (f"{x['name']} — {x['subtitle']}", f"../{x['slug']}/", x["badge"])


def prepare_media():
    MEDIA_DIR.mkdir(parents=True, exist_ok=True)
    for app in WINDOWS_APPS:
        slug = app["slug"]
        sa = SCRATCH_DIR / f"{slug}-win" / "store_assets"
        logo = sa / "logo-300x300.png"
        hero = sa / "screenshot-1-hero-1920x1080.png"
        if not hero.exists():
            cands = sorted(sa.glob("screenshot-1-*.png"))
            if cands:
                hero = cands[0]
        if logo.exists():
            im = Image.open(logo).convert("RGBA").resize((128, 128), Image.Resampling.LANCZOS)
            im.save(MEDIA_DIR / f"{slug}-icon.png", optimize=True)
        if hero.exists():
            im = Image.open(hero).convert("RGB").resize((1280, 720), Image.Resampling.LANCZOS)
            im.save(MEDIA_DIR / f"{slug}-hero.jpg", format="JPEG", quality=88, optimize=True)

    # Generate clean 1200x630 Open Graph banner for homepage
    og = Image.new("RGB", (1200, 630), (9, 13, 19))
    d = ImageDraw.Draw(og)
    d.rounded_rectangle([26, 26, 1174, 604], radius=28, fill=(14, 20, 29), outline=(56, 189, 248), width=4)
    f_big = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 64)
    f_sub = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 28)
    f_sm = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 22)
    d.text((70, 76), "SlateDesk by PRGROW", font=f_big, fill=(248, 250, 252))
    d.text((70, 162), "25 Native, 100% Offline Utilities for Windows 11, Browsers & Stream Deck", font=f_sub, fill=(148, 163, 184))
    d.rounded_rectangle([70, 232, 1130, 304], radius=16, fill=(13, 59, 46), outline=(16, 185, 129), width=2)
    d.text((98, 253), "14 Windows 11 Apps (7-Day Free Trials)  ·  5 Browser Extensions  ·  6 Stream Deck Plugins", font=f_sm, fill=(167, 243, 208))

    # Row of 7 crisp icons across bottom
    sample_slugs = [
        ("offlinepdf", "OfflinePDF"),
        ("quickrename", "QuickRename"),
        ("focusdim", "FocusDim"),
        ("miclock", "MicLock"),
        ("colordrop", "ColorDrop"),
        ("stayawake", "StayAwake"),
        ("capsglow", "CapsGlow"),
    ]
    f_lbl = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 18)
    for i, (s, label) in enumerate(sample_slugs):
        p = MEDIA_DIR / f"{s}-icon.png"
        if p.exists():
            ic = Image.open(p).convert("RGBA").resize((112, 112), Image.Resampling.LANCZOS)
            x0 = 76 + i * 154
            og.paste(ic, (x0, 360), ic)
            bb = d.textbbox((0, 0), label, font=f_lbl)
            tw = bb[2] - bb[0]
            d.text((x0 + (112 - tw) // 2, 486), label, font=f_lbl, fill=(203, 213, 225))
    d.text((70, 548), "Zero Cloud Uploads  ·  Zero Subscriptions  ·  Zero Telemetry", font=f_sm, fill=(56, 189, 248))
    og.save(MEDIA_DIR / "og-suite.jpg", format="JPEG", quality=90, optimize=True)


def render_related(slugs):
    if not slugs:
        return ""
    cards = []
    for s in slugs:
        if s not in LOOKUP:
            continue
        title, href, tag = LOOKUP[s]
        cards.append(
            f'<a class="rel-card" href="{href}">'
            f'<span class="rel-tag">{html.escape(tag)}</span>'
            f'<strong>{html.escape(title)}</strong>'
            f'</a>'
        )
    if not cards:
        return ""
    return (
        '<div class="card"><h2>Related Offline Tools</h2>'
        '<div class="rel-grid">' + "".join(cards) + '</div></div>'
    )


def render_faqs(faqs):
    if not faqs:
        return ""
    items = []
    for q, a in faqs:
        items.append(
            f'<details class="faq-item"><summary>{html.escape(q)}</summary>'
            f'<p>{a}</p></details>'
        )
    return '<div class="card"><h2>Frequently Asked Questions</h2>' + "".join(items) + '</div>'


PAGE_CSS = """
    :root { --bg:#080c11; --card:#131b26; --border:#243346; --text:#f1f5f9; --muted:#94a3b8; --accent:__ACCENT__; }
    * { box-sizing:border-box; }
    body { margin:0; background:radial-gradient(circle at 15% 0%, #0d2233, var(--bg) 52%); color:var(--text); font:16px/1.65 -apple-system,Segoe UI,sans-serif; }
    a { color:var(--accent); text-decoration:none; }
    a:hover { text-decoration:underline; }
    .wrap { max-width:920px; margin:0 auto; padding:38px 22px 68px; }
    .crumb { font-size:14px; color:var(--muted); margin-bottom:18px; }
    .hero-head { display:flex; align-items:center; gap:18px; margin-bottom:12px; }
    .app-icon { width:64px; height:64px; border-radius:14px; border:1px solid var(--border); flex-shrink:0; }
    h1 { font-size:38px; margin:0; line-height:1.15; letter-spacing:-0.4px; }
    .sub-pill { display:inline-block; font-size:12px; font-weight:800; padding:3px 10px; border-radius:999px; background:#0d3b2e; color:#a7f3d0; border:1px solid #10b98166; margin-top:6px; }
    .lead { color:var(--muted); font-size:18px; margin:12px 0 22px; }
    .cta-row { display:flex; gap:12px; flex-wrap:wrap; margin:0 0 24px; }
    .cta-btn { display:inline-block; background:var(--accent); color:#090d13; font-weight:800; padding:11px 20px; border-radius:10px; font-size:15px; }
    .cta-btn:hover { text-decoration:none; opacity:0.92; }
    .cta-sec { display:inline-block; background:#182334; color:#e2e8f0; border:1px solid #334155; font-weight:700; padding:10px 18px; border-radius:10px; font-size:14.5px; }
    .cta-sec:hover { text-decoration:none; border-color:var(--accent); }
    .demo-img { width:100%; border-radius:14px; border:1px solid var(--border); display:block; margin:0 0 22px; }
    .card { background:var(--card); border:1px solid var(--border); border-radius:16px; padding:22px 24px; margin-bottom:18px; }
    h2 { margin:0 0 12px; font-size:21px; color:#e2e8f0; }
    ul { margin:0; padding-left:20px; color:#cbd5e1; }
    li { margin-bottom:8px; }
    code { background:#0b111a; padding:2px 6px; border-radius:5px; color:#7dd3fc; font-size:14px; }
    .faq-item { border-top:1px solid #223044; padding:12px 0; }
    .faq-item:first-of-type { border-top:0; padding-top:4px; }
    .faq-item summary { cursor:pointer; font-weight:700; color:#f8fafc; font-size:15.5px; }
    .faq-item p { margin:8px 0 0; color:#cbd5e1; font-size:14.5px; }
    .rel-grid { display:grid; grid-template-columns:repeat(3,1fr); gap:12px; }
    @media (max-width:720px) { .rel-grid { grid-template-columns:1fr; } h1 { font-size:30px; } }
    .rel-card { background:#0e1520; border:1px solid #24364e; border-radius:12px; padding:14px; display:flex; flex-direction:column; gap:6px; color:#f1f5f9; }
    .rel-card:hover { border-color:var(--accent); text-decoration:none; }
    .rel-tag { font-size:11px; font-weight:700; color:#94a3b8; }
"""


def build_windows_pages():
    for app in WINDOWS_APPS:
        slug = app["slug"]
        out_dir = DOCS_DIR / slug
        out_dir.mkdir(parents=True, exist_ok=True)
        store_url = f"https://apps.microsoft.com/detail/{app['store_id']}"
        privacy_url = f"https://github.com/PRGROW/prgrow-marketplace-docs/blob/main/{slug}/PRIVACY.md"
        canon = f"{BASE_URL}/{slug}/"
        og_img = f"{BASE_URL}/media/{slug}-hero.jpg"

        gif_exists = (MEDIA_DIR / f"{slug}-preview.gif").exists()
        hero_src = f"../media/{slug}-preview.gif" if gif_exists else f"../media/{slug}-hero.jpg"
        icon_html = f'<img class="app-icon" src="../media/{slug}-icon.png" alt="{html.escape(app["name"])} icon" />' if (MEDIA_DIR / f"{slug}-icon.png").exists() else ""

        app_ld = {
            "@context": "https://schema.org",
            "@type": "SoftwareApplication",
            "name": f"{app['name']} - {app['subtitle']}",
            "applicationCategory": "UtilitiesApplication",
            "operatingSystem": "Windows 11, Windows 10",
            "url": canon,
            "downloadUrl": store_url,
            "image": og_img,
            "description": app["meta_desc"],
            "publisher": {"@type": "Organization", "name": "PRGROW / SlateDesk", "url": BASE_URL + "/"},
            "offers": {
                "@type": "Offer",
                "price": app["price"],
                "priceCurrency": "USD",
                "availability": "https://schema.org/InStock",
                "url": store_url,
            },
        }
        faq_ld = {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": q,
                    "acceptedAnswer": {"@type": "Answer", "text": a.replace("<code>", "").replace("</code>", "").replace("<strong>", "").replace("</strong>", "")},
                }
                for q, a in app["faqs"]
            ],
        }

        bullets_html = "\n".join(f"        <li>{b}</li>" for b in app["bullets"])
        page_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{html.escape(app["seo_title"])}</title>
  <meta name="description" content="{html.escape(app["meta_desc"])}" />
  <link rel="canonical" href="{canon}" />
  <meta property="og:type" content="website" />
  <meta property="og:title" content="{html.escape(app["seo_title"])}" />
  <meta property="og:description" content="{html.escape(app["meta_desc"])}" />
  <meta property="og:url" content="{canon}" />
  <meta property="og:image" content="{og_img}" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{html.escape(app["seo_title"])}" />
  <meta name="twitter:description" content="{html.escape(app["meta_desc"])}" />
  <meta name="twitter:image" content="{og_img}" />
  <script type="application/ld+json">{json.dumps(app_ld, ensure_ascii=False)}</script>
  <script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>
  <style>{PAGE_CSS.replace("__ACCENT__", app["accent"])}</style>
</head>
<body>
  <div class="wrap">
    <div class="crumb"><a href="../">&larr; SlateDesk Suite</a> / {html.escape(app["name"])} (Windows 11)</div>
    <div class="hero-head">
      {icon_html}
      <div>
        <h1>{html.escape(app["name"])} &mdash; {html.escape(app["subtitle"])}</h1>
        <span class="sub-pill">100% OFFLINE &middot; WINDOWS 11 &middot; ${app["price"]} ONE-TIME + 7-DAY FREE TRIAL</span>
      </div>
    </div>
    <p class="lead">{app["lead"]}</p>
    <div class="cta-row">
      <a class="cta-btn" href="{store_url}">Get {html.escape(app["name"])} on Microsoft Store &mdash; ${app["price"]} (7-Day Free Trial) &rarr;</a>
      <a class="cta-sec" href="{privacy_url}">Privacy Policy</a>
      <a class="cta-sec" href="https://github.com/PRGROW/prgrow-marketplace-docs/issues">Support</a>
    </div>
    <img class="demo-img" src="{hero_src}" alt="{html.escape(app["name"])} for Windows 11 preview" />
    <div class="card">
      <h2>Key Features &amp; Quick Start</h2>
      <ul>
{bullets_html}
      </ul>
    </div>
    {render_faqs(app["faqs"])}
    {render_related(app["related"])}
    <div class="card">
      <h2>Privacy &amp; Support</h2>
      <ul>
        <li>100% offline native desktop utility &mdash; zero cloud uploads, zero accounts, zero subscriptions, zero telemetry.</li>
        <li><a href="{privacy_url}">Privacy Policy</a> &middot; <a href="https://github.com/PRGROW/prgrow-marketplace-docs/issues">GitHub Support Issues</a> &middot; <a href="../">Browse all 25 SlateDesk tools</a></li>
      </ul>
    </div>
  </div>
</body>
</html>
"""
        (out_dir / "index.html").write_text(page_html, encoding="utf-8")


def build_extension_pages():
    for ext in EXTENSIONS:
        slug = ext["slug"]
        out_dir = DOCS_DIR / slug
        out_dir.mkdir(parents=True, exist_ok=True)
        privacy_url = f"https://github.com/PRGROW/prgrow-marketplace-docs/blob/main/{slug}/PRIVACY.md"
        canon = f"{BASE_URL}/{slug}/"
        og_img = f"{BASE_URL}/media/og-suite.jpg"

        ctas = []
        if ext["chrome_url"]:
            ctas.append(f'<a class="cta-btn" href="{ext["chrome_url"]}">Add to Chrome (Free) &rarr;</a>')
        if ext["edge_url"]:
            cls = "cta-btn" if not ctas else "cta-sec"
            ctas.append(f'<a class="{cls}" href="{ext["edge_url"]}">Add to Microsoft Edge &rarr;</a>')
        if ext["firefox_url"]:
            cls = "cta-btn" if not ctas else "cta-sec"
            ctas.append(f'<a class="{cls}" href="{ext["firefox_url"]}">Add to Firefox &rarr;</a>')

        primary_dl = ext["chrome_url"] or ext["edge_url"] or ext["firefox_url"]
        app_ld = {
            "@context": "https://schema.org",
            "@type": "SoftwareApplication",
            "name": f"{ext['name']} - {ext['subtitle']}",
            "applicationCategory": "BrowserApplication",
            "operatingSystem": "Chrome, Microsoft Edge, Firefox",
            "url": canon,
            "downloadUrl": primary_dl,
            "description": ext["meta_desc"],
            "publisher": {"@type": "Organization", "name": "PRGROW / SlateDesk", "url": BASE_URL + "/"},
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD", "url": primary_dl},
        }
        faq_ld = {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                for q, a in ext["faqs"]
            ],
        }
        bullets_html = "\n".join(f"        <li>{b}</li>" for b in ext["bullets"])

        page_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{html.escape(ext["seo_title"])}</title>
  <meta name="description" content="{html.escape(ext["meta_desc"])}" />
  <link rel="canonical" href="{canon}" />
  <meta property="og:type" content="website" />
  <meta property="og:title" content="{html.escape(ext["seo_title"])}" />
  <meta property="og:description" content="{html.escape(ext["meta_desc"])}" />
  <meta property="og:url" content="{canon}" />
  <meta property="og:image" content="{og_img}" />
  <meta name="twitter:card" content="summary_large_image" />
  <script type="application/ld+json">{json.dumps(app_ld, ensure_ascii=False)}</script>
  <script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>
  <style>{PAGE_CSS.replace("__ACCENT__", ext["accent"])}</style>
</head>
<body>
  <div class="wrap">
    <div class="crumb"><a href="../">&larr; SlateDesk Suite</a> / {html.escape(ext["name"])} (Browser Extension)</div>
    <h1>{html.escape(ext["name"])} &mdash; {html.escape(ext["subtitle"])}</h1>
    <span class="sub-pill">100% OFFLINE MV3 &middot; {html.escape(ext["price_badge"])}</span>
    <p class="lead">{ext["lead"]}</p>
    <div class="cta-row">
      {"".join(ctas)}
    </div>
    <div class="card">
      <h2>Quick Start &amp; Features</h2>
      <ul>
{bullets_html}
      </ul>
    </div>
    {render_faqs(ext["faqs"])}
    {render_related(ext["related"])}
    <div class="card">
      <h2>Privacy &amp; Support</h2>
      <ul>
        <li>100% local Manifest V3 browser extension &mdash; zero cloud scraping, zero keylogging, zero subscriptions.</li>
        <li><a href="{privacy_url}">Privacy Policy</a> &middot; <a href="https://github.com/PRGROW/prgrow-marketplace-docs/issues">GitHub Support Issues</a> &middot; <a href="../">Browse all 25 SlateDesk tools</a></li>
      </ul>
    </div>
  </div>
</body>
</html>
"""
        (out_dir / "index.html").write_text(page_html, encoding="utf-8")


def build_free_streamdeck_pages():
    for pl in STREAMDECK_PLUGINS:
        if pl.get("preserve_existing"):
            continue
        slug = pl["slug"]
        out_dir = DOCS_DIR / slug
        out_dir.mkdir(parents=True, exist_ok=True)
        canon = f"{BASE_URL}/{slug}/"
        bullets_html = "\n".join(f"        <li>{b}</li>" for b in pl["bullets"])
        page_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{html.escape(pl["name"])} — Free Elgato Stream Deck Plugin | SlateDesk</title>
  <meta name="description" content="{html.escape(pl["name"])} — {html.escape(pl["subtitle"])}. Free, open-source Elgato Stream Deck plugin by PRGROW." />
  <link rel="canonical" href="{canon}" />
  <meta property="og:type" content="website" />
  <meta property="og:title" content="{html.escape(pl["name"])} — Free Elgato Stream Deck Plugin" />
  <meta property="og:image" content="{BASE_URL}/media/og-suite.jpg" />
  <style>{PAGE_CSS.replace("__ACCENT__", pl["accent"])}</style>
</head>
<body>
  <div class="wrap">
    <div class="crumb"><a href="../">&larr; SlateDesk Suite</a> / {html.escape(pl["name"])} (Stream Deck)</div>
    <h1>{html.escape(pl["name"])} &mdash; {html.escape(pl["subtitle"])}</h1>
    <span class="sub-pill">{html.escape(pl["badge"])}</span>
    <p class="lead">{pl["lead"]}</p>
    <div class="cta-row">
      <a class="cta-btn" href="{pl["primary_url"]}">{html.escape(pl["primary_label"])}</a>
      <a class="cta-sec" href="{pl["secondary_url"]}">{html.escape(pl["secondary_label"])}</a>
    </div>
    <div class="card">
      <h2>Highlights</h2>
      <ul>
{bullets_html}
      </ul>
    </div>
    {render_related(pl["related"])}
  </div>
</body>
</html>
"""
        (out_dir / "index.html").write_text(page_html, encoding="utf-8")


def build_homepage():
    win_cards = []
    for app in WINDOWS_APPS:
        slug = app["slug"]
        store_url = f"https://apps.microsoft.com/detail/{app['store_id']}"
        privacy_url = f"https://github.com/PRGROW/prgrow-marketplace-docs/blob/main/{slug}/PRIVACY.md"
        search_terms = f"{app['name']} {app['subtitle']} {app['alt_to']} {app['lead']} windows".lower()
        win_cards.append(f"""      <div class="card" data-cat="win" data-q="{html.escape(search_terms)}">
        <div class="card-top">
          <img class="card-icon" src="media/{slug}-icon.png" alt="{html.escape(app['name'])}" loading="lazy" />
          <div>
            <span class="pill store">WINDOWS 11 &middot; ${app['price']} + 7-DAY TRIAL</span>
            <h2>{html.escape(app['name'])} &mdash; {html.escape(app['subtitle'])}</h2>
          </div>
        </div>
        <p>{app['lead']}</p>
        <div class="links">
          <a class="cta" href="{store_url}">Microsoft Store &rarr;</a>
          <a href="{slug}/">Demo &amp; FAQ</a>
          <a href="{privacy_url}">Privacy</a>
        </div>
      </div>""")

    ext_cards = []
    for ext in EXTENSIONS:
        slug = ext["slug"]
        privacy_url = f"https://github.com/PRGROW/prgrow-marketplace-docs/blob/main/{slug}/PRIVACY.md"
        search_terms = f"{ext['name']} {ext['subtitle']} {ext['alt_to']} {ext['lead']} chrome edge firefox extension".lower()
        store_links = []
        if ext["chrome_url"]:
            store_links.append(f'<a class="cta" href="{ext["chrome_url"]}">Chrome &rarr;</a>')
        if ext["edge_url"]:
            store_links.append(f'<a class="cta" href="{ext["edge_url"]}">Edge &rarr;</a>')
        if ext["firefox_url"]:
            store_links.append(f'<a class="cta" href="{ext["firefox_url"]}">Firefox &rarr;</a>')
        store_links.append(f'<a href="{slug}/">Guide</a>')
        store_links.append(f'<a href="{privacy_url}">Privacy</a>')
        ext_cards.append(f"""      <div class="card" data-cat="ext" data-q="{html.escape(search_terms)}">
        <span class="pill ext">{html.escape(ext['price_badge'])}</span>
        <h2>{html.escape(ext['name'])} &mdash; {html.escape(ext['subtitle'])}</h2>
        <p>{ext['lead']}</p>
        <div class="links">
          {" ".join(store_links)}
        </div>
      </div>""")

    sd_cards = []
    for pl in STREAMDECK_PLUGINS:
        slug = pl["slug"]
        search_terms = f"{pl['name']} {pl['subtitle']} {pl['lead']} elgato stream deck".lower()
        if pl.get("primary_url"):
            links = (
                f'<a class="cta" href="{pl["primary_url"]}">GitHub Release &rarr;</a> '
                f'<a href="{slug}/">Overview</a> '
                f'<a href="{pl["secondary_url"]}">{html.escape(pl["secondary_label"])}</a>'
            )
        else:
            links = (
                f'<a href="{slug}/">Setup Guide &amp; FAQ &rarr;</a> '
                f'<a href="https://github.com/PRGROW/prgrow-marketplace-docs/blob/main/{slug}/PRIVACY.md">Privacy Policy</a>'
            )
        sd_cards.append(f"""      <div class="card" data-cat="sd" data-q="{html.escape(search_terms)}">
        <span class="pill {pl['pill_cls']}">{html.escape(pl['badge'])}</span>
        <h2>{html.escape(pl['name'])} &mdash; {html.escape(pl['subtitle'])}</h2>
        <p>{pl['lead']}</p>
        <div class="links">
          {links}
        </div>
      </div>""")

    alt_rows = []
    for legacy, ours, href, why in ALTERNATIVES:
        alt_rows.append(
            f'      <tr><td>{html.escape(legacy)}</td>'
            f'<td><a href="{href}"><strong>{html.escape(ours)} &rarr;</strong></a></td>'
            f'<td>{html.escape(why)}</td></tr>'
        )

    item_list_ld = {
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": "SlateDesk Offline Software Suite by PRGROW",
        "numberOfItems": len(WINDOWS_APPS) + len(EXTENSIONS) + len(STREAMDECK_PLUGINS),
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": f"{a['name']} - {a['subtitle']}", "url": f"{BASE_URL}/{a['slug']}/"}
            for i, a in enumerate(WINDOWS_APPS)
        ],
    }

    index_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <meta name="google-site-verification" content="UV7BOPPh0AZke7oaiNEL1zGDOrq3uCIJsXn901wH4zA" />
  <meta name="msvalidate.01" content="C66FBF023581B09CB640952DFA51BE86" />
  <title>SlateDesk by PRGROW — 25 Offline Windows 11 Apps, Browser Extensions &amp; Stream Deck Plugins</title>
  <meta name="description" content="25 fast, 100% offline utilities for Windows 11 (Microsoft Store with 7-day free trials), Chrome/Edge/Firefox, and Elgato Stream Deck. Zero cloud uploads, zero subscriptions, zero telemetry." />
  <link rel="canonical" href="{BASE_URL}/" />
  <meta property="og:type" content="website" />
  <meta property="og:title" content="SlateDesk by PRGROW — 25 Offline Windows 11 Apps, Extensions &amp; Stream Deck Plugins" />
  <meta property="og:description" content="Native, 100% local &amp; offline utilities across Microsoft Store (Windows 11), Chrome/Edge/Firefox, and Elgato Stream Deck. Zero subscriptions." />
  <meta property="og:url" content="{BASE_URL}/" />
  <meta property="og:image" content="{BASE_URL}/media/og-suite.jpg" />
  <meta name="twitter:card" content="summary_large_image" />
  <script type="application/ld+json">{json.dumps(item_list_ld, ensure_ascii=False)}</script>
  <style>
    :root {{ --bg:#080c11; --card:#131b26; --border:#243346; --text:#f1f5f9; --muted:#94a3b8; }}
    * {{ box-sizing:border-box; }}
    body {{ margin:0; background:radial-gradient(circle at 20% 0%, #102030, var(--bg) 52%); color:var(--text); font:16px/1.6 -apple-system,Segoe UI,sans-serif; }}
    a {{ color:#60a5fa; text-decoration:none; }}
    a:hover {{ text-decoration:underline; }}
    .wrap {{ max-width:1080px; margin:0 auto; padding:44px 22px 72px; }}
    .hero {{ margin-bottom:28px; }}
    .brand-tag {{ display:inline-block; font-size:12px; font-weight:800; letter-spacing:0.6px; text-transform:uppercase; padding:4px 12px; border-radius:999px; background:#0d3b2e; color:#a7f3d0; border:1px solid #10b98166; margin-bottom:12px; }}
    h1 {{ font-size:44px; margin:0 0 10px; letter-spacing:-0.6px; line-height:1.1; }}
    p.lead {{ color:var(--muted); margin:0 0 20px; font-size:18px; max-width:860px; }}
    .trust-bar {{ display:flex; gap:10px; flex-wrap:wrap; margin-bottom:24px; }}
    .trust-chip {{ font-size:13px; font-weight:700; color:#cbd5e1; background:#101926; border:1px solid #24364e; padding:6px 12px; border-radius:10px; }}
    .controls {{ display:flex; gap:10px; flex-wrap:wrap; align-items:center; margin-bottom:22px; }}
    .filter-btn {{ background:#131b26; color:#cbd5e1; border:1px solid #2a3d55; border-radius:999px; padding:7px 15px; font-size:13.5px; font-weight:700; cursor:pointer; }}
    .filter-btn.active, .filter-btn:hover {{ background:#0e4a6e; color:#f8fafc; border-color:#38bdf8; }}
    .search-box {{ margin-left:auto; min-width:250px; background:#0b111a; color:#f8fafc; border:1px solid #2a3d55; border-radius:10px; padding:8px 14px; font-size:14px; outline:none; }}
    .search-box:focus {{ border-color:#38bdf8; }}
    .section-title {{ font-size:20px; font-weight:800; margin:34px 0 14px; color:#e2e8f0; display:flex; align-items:center; gap:10px; flex-wrap:wrap; }}
    .section-title span {{ font-size:12px; font-weight:700; padding:3px 10px; border-radius:999px; background:#142234; color:#93c5fd; border:1px solid #2b4464; }}
    .grid {{ display:grid; grid-template-columns:repeat(2,1fr); gap:18px; }}
    @media (max-width:760px) {{ .grid {{ grid-template-columns:1fr; }} .search-box {{ margin-left:0; width:100%; }} h1 {{ font-size:34px; }} }}
    .card {{ background:var(--card); border:1px solid var(--border); border-radius:16px; padding:20px 22px; display:flex; flex-direction:column; transition:border-color 0.15s ease; }}
    .card:hover {{ border-color:#3b5878; }}
    .card-top {{ display:flex; gap:14px; align-items:flex-start; margin-bottom:10px; }}
    .card-icon {{ width:52px; height:52px; border-radius:12px; border:1px solid #24364e; flex-shrink:0; }}
    .pill {{ display:inline-block; font-size:11px; font-weight:800; padding:2px 9px; border-radius:999px; margin-bottom:6px; align-self:flex-start; }}
    .store {{ background:#1c1634; color:#c4b5fd; border:1px solid #a78bfa66; }}
    .ext {{ background:#0e2e26; color:#6ee7b7; border:1px solid #10b98166; }}
    .pro {{ background:#102938; color:#38bdf8; border:1px solid #38bdf866; }}
    .free {{ background:#11291e; color:#4ade80; border:1px solid #22c55e66; }}
    .card h2 {{ margin:0 0 4px; font-size:19.5px; line-height:1.25; }}
    .card p {{ color:var(--muted); margin:0 0 14px; font-size:14.2px; flex:1; }}
    .links {{ display:flex; gap:14px; flex-wrap:wrap; font-weight:700; font-size:13.8px; }}
    .cta {{ color:#34d399; }}
    .alt-card {{ background:var(--card); border:1px solid var(--border); border-radius:16px; padding:22px; margin-top:42px; overflow-x:auto; }}
    .alt-card h2 {{ margin:0 0 6px; font-size:22px; }}
    .alt-card p {{ margin:0 0 16px; color:var(--muted); font-size:14.5px; }}
    table {{ width:100%; border-collapse:collapse; font-size:14px; }}
    th, td {{ text-align:left; padding:10px 12px; border-top:1px solid #202e40; }}
    th {{ color:#94a3b8; font-size:12px; text-transform:uppercase; letter-spacing:0.5px; border-top:0; }}
    .hidden {{ display:none !important; }}
  </style>
</head>
<body>
  <div class="wrap">
    <div class="hero">
      <span class="brand-tag">100% Local &amp; Offline Software &middot; Zero Subscriptions</span>
      <h1>SlateDesk by PRGROW</h1>
      <p class="lead">25 fast, privacy-first utilities across <strong>Windows 11 (Microsoft Store)</strong>, <strong>Chrome / Edge / Firefox</strong>, and <strong>Elgato Stream Deck</strong> &mdash; built to run locally on your machine with zero cloud uploads and zero telemetry.</p>
      <div class="trust-bar">
        <span class="trust-chip">14 Windows 11 Apps (7-Day Free Trials)</span>
        <span class="trust-chip">5 Cross-Browser MV3 Extensions</span>
        <span class="trust-chip">6 Elgato Stream Deck Plugins</span>
        <span class="trust-chip">Zero Subscriptions &middot; Zero Telemetry</span>
      </div>
    </div>

    <div class="controls">
      <button class="filter-btn active" data-filter="all">All 25 Tools</button>
      <button class="filter-btn" data-filter="win">Windows 11 (14)</button>
      <button class="filter-btn" data-filter="ext">Browser Extensions (5)</button>
      <button class="filter-btn" data-filter="sd">Stream Deck (6)</button>
      <input class="search-box" id="toolSearch" type="search" placeholder="Search tools (e.g. PDF, OLED, mic, rename)..." aria-label="Search SlateDesk tools" />
    </div>

    <div class="section-block" data-sec="win">
      <div class="section-title">Windows 11 Desktop Apps <span>14 Apps &middot; Microsoft Store &middot; 7-Day Free Trials &middot; 7 Languages</span></div>
      <div class="grid">
{chr(10).join(win_cards)}
      </div>
    </div>

    <div class="section-block" data-sec="ext">
      <div class="section-title">Browser Extensions <span>5 Extensions &middot; Chrome, Edge &amp; Firefox &middot; 100% Offline MV3</span></div>
      <div class="grid">
{chr(10).join(ext_cards)}
      </div>
    </div>

    <div class="section-block" data-sec="sd">
      <div class="section-title">Elgato Stream Deck Plugins <span>6 Plugins &middot; SDK v3 &middot; Free &amp; Pro</span></div>
      <div class="grid">
{chr(10).join(sd_cards)}
      </div>
    </div>

    <div class="alt-card">
      <h2>Looking for an Offline Alternative?</h2>
      <p>Replace cloud-upload websites, subscription bloat, and noisy background utilities with lightweight native SlateDesk tools that keep your files and data strictly on your computer.</p>
      <table>
        <thead><tr><th>Popular Tool / Problem</th><th>Offline SlateDesk Alternative</th><th>Why Switch</th></tr></thead>
        <tbody>
{chr(10).join(alt_rows)}
        </tbody>
      </table>
    </div>

    <p style="margin-top:36px;color:var(--muted);font-size:14px;">Explore <a href="https://github.com/PRGROW">github.com/PRGROW</a> or open a support ticket anytime at <a href="https://github.com/PRGROW/prgrow-marketplace-docs/issues">PRGROW Support Issues</a>.</p>
  </div>
  <script>
    (function() {{
      var activeCat = 'all';
      var btns = document.querySelectorAll('.filter-btn');
      var search = document.getElementById('toolSearch');
      var cards = document.querySelectorAll('.card');
      var secs = document.querySelectorAll('.section-block');
      function apply() {{
        var q = (search.value || '').trim().toLowerCase();
        cards.forEach(function(c) {{
          var catOk = activeCat === 'all' || c.dataset.cat === activeCat;
          var qOk = !q || (c.dataset.q || '').indexOf(q) !== -1;
          c.classList.toggle('hidden', !(catOk && qOk));
        }});
        secs.forEach(function(s) {{
          var any = s.querySelectorAll('.card:not(.hidden)').length > 0;
          s.classList.toggle('hidden', !any);
        }});
      }}
      btns.forEach(function(b) {{
        b.addEventListener('click', function() {{
          btns.forEach(function(x) {{ x.classList.remove('active'); }});
          b.classList.add('active');
          activeCat = b.dataset.filter;
          apply();
        }});
      }});
      search.addEventListener('input', apply);
    }})();
  </script>
</body>
</html>
"""
    (DOCS_DIR / "index.html").write_text(index_html, encoding="utf-8")


def build_sitemap_and_robots():
    urls = [f"{BASE_URL}/"]
    for a in WINDOWS_APPS:
        urls.append(f"{BASE_URL}/{a['slug']}/")
    for e in EXTENSIONS:
        urls.append(f"{BASE_URL}/{e['slug']}/")
    for s in STREAMDECK_PLUGINS:
        urls.append(f"{BASE_URL}/{s['slug']}/")

    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for i, u in enumerate(urls):
        prio = "1.0" if i == 0 else "0.8"
        lines.append(f"  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod><priority>{prio}</priority></url>")
    lines.append("</urlset>\n")
    (DOCS_DIR / "sitemap.xml").write_text("\n".join(lines), encoding="utf-8")

    robots = f"User-agent: *\nAllow: /\n\nSitemap: {BASE_URL}/sitemap.xml\n"
    (DOCS_DIR / "robots.txt").write_text(robots, encoding="utf-8")
    print(f"Generated {len(urls)} canonical URLs in docs/sitemap.xml + docs/robots.txt")


if __name__ == "__main__":
    prepare_media()
    build_windows_pages()
    build_extension_pages()
    build_free_streamdeck_pages()
    build_homepage()
    build_sitemap_and_robots()
    print("SlateDesk GitHub Pages build complete!")

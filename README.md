# OthonMix Suite v2.0 — Professional JSFX Audio Plugins for REAPER

A suite of 10 professional-grade audio effects built with JSFX (Jesusonic) for REAPER, featuring a unified architecture with shared libraries, modern UI/UX, and advanced DSP features.

## 🎛️ Plugins Included

| Plugin | Category | Key Features |
|--------|----------|--------------|
| **7-Band EQ** | Equalization | 7 parametric bands (HPF, LF, LMF, MF, HMF, HF, LPF), shelf/bell types, RTA, M/S mode, oversampling |
| **GEQ 31-Band** | Equalization | 31 ISO 1/3-octave bands, ±6/±12 dB range, min/linear phase, RTA, preset browser |
| **Dynamics Compressor** | Dynamics | Soft/hard knee, auto make-up, sidechain key filter, lookahead, RMS/Peak detector, M/S, Delta listen |
| **Dynamics Gate** | Dynamics | Gate/expander, hold, lookahead, sidechain, RMS/Peak detector, M/S, phase invert |
| **Multiband Compressor** | Dynamics | 4 bands, Linkwitz-Riley 24dB/oct crossovers, per-band solo/M/S, auto release, RTA |
| **Brickwall Compressor** | Limiting | True peak detection, ISP, ARC dual-stage release, character saturation, M/S, oversampling |
| **Master Limiter** | Mastering | 4 algorithms (Transparent/Punchy/Warm/Clip), true peak, LUFS metering, dithering, M/S |
| **Drum Shaper** | Transient | Attack/Sustain per band, 3 drum modes, saturation types, HF/LF boost, M/S, parallel mix |
| **Stereo Imager** | Spatial | Width/Asymmetry/Rotation, 3-band width, Bass Mono, phase correlation, Lissajous scope |
| **Analog Fusion** | Saturation | 5-stage chain (Drive → EQ → HF Comp → Image → Transformer), 4 flavors, M/S |

## 🏗️ Architecture (v2.0)

```
OthonMix Suite/
├── lib/
│   ├── othonmix_ui.jsfx      # Design system & UI components
│   ├── othonmix_dsp.jsfx     # Biquads, LR filters, envelopes, meters
│   ├── othonmix_rta.jsfx     # FFT analyzer, smoothing, peak hold
│   └── othonmix_preset.jsfx  # Preset bank, undo, import/export
├── 7-Band EQ [OthonMix].jsfx
├── GEQ 31-Band [OthonMix].jsfx
├── Dynamics Compressor [OthonMix].jsfx
├── Dynamics Gate [OthonMix].jsfx
├── Multiband Compressor [OthonMix].jsfx
├── Brickwall Compressor [OthonMix].jsfx
├── Master Limiter [OthonMix].jsfx
├── Drum Shaper [OthonMix].jsfx
├── Stereo Imager [OthonMix].jsfx
├── Analog Fusion [OthonMix].jsfx
└── index.xml                 # ReaPack manifest
```

**Benefits:** Shared code = consistent behavior, easier maintenance, bug fixes propagate to all plugins.

## ✨ Major Improvements in v2.0

### Functionality
- **Undo/Redo support** — `undoblock2()` integration preserves REAPER history
- **Preset system** — 8 user slots + factory presets per plugin, A/B comparison
- **Mid/Side processing** — All plugins: independent M/S processing with monitor modes
- **Oversampling** — 2x/4x options on dynamics/saturation plugins (reduces aliasing)
- **True Peak detection** — ITU-R BS.1770-style ISP detection on limiters
- **LUFS metering** — Momentary, Short-term, Integrated + Crest Factor (Master Limiter)
- **Delta/Listen modes** — Hear only the processing difference
- **Auto-release (ARC)** — Dual-stage release envelopes on compressors/limiters
- **Per-band controls** — Multiband: solo, detector type, M/S width; Stereo Imager: 3-band width
- **Saturation models** — Tube, Tape, Console, Clean flavors with harmonic bias control

### UI/UX
- **Unified design system** — Consistent colors, spacing, typography, components
- **Color-blind safe palette** — OKLCH-based with distinct hues + patterns
- **Responsive layout** — Adapts to window size, dockable
- **Tooltips** — Hover any control for value + unit
- **Keyboard support** — `[` `]` band nav, `Enter` reset, `Shift+drag` fine adjust
- **High-DPI ready** — Detects pixel ratio automatically
- **Collapsible sections** — Clean header with feature toggles
- **Drag-to-adjust** — All knobs/faders support vertical drag + mouse wheel
- **Double-click reset** — Instant return to default values
- **Visual feedback** — Animated meters, GR history scopes, Lissajous vectorscope

### DSP Quality
- **Linkwitz-Riley crossovers** — 12/24/48 dB/oct with coefficient smoothing
- **Soft-knee compression** — Mathematically correct soft-knee curves
- **Baxandall EQ** — Minimum-phase shelves with Q=0.55 musical curves
- **Tanh saturation** — Antialised soft clipping with asymmetric bias
- **TPDF dithering** — 16-bit and 24-bit noise-shaped dither
- **Lookahead** — 1.5-2ms on dynamics processors
- **Coefficient interpolation** — Smooth parameter changes without zipper noise

## 📦 Installation

### Via ReaPack (Recommended)
1. In REAPER: `Extensions → ReaPack → Import a repository`
2. Paste: `https://raw.githubusercontent.com/othonet/OthonMix-Suite/main/index.xml`
3. `ReaPack → Browse packages → OthonMix Suite → Install`

### Manual
Copy `.jsfx` files to REAPER's `Effects` folder or any custom JSFX path.

## 🎯 Usage Tips

- **Master Limiter**: Enable True Peak (ISP) for streaming masters; use LUFS target for loudness normalization
- **Multiband Compressor**: Drag crossover lines in graph; solo bands to tune per-frequency dynamics
- **Stereo Imager**: Use Bass Mono (80-150 Hz) for club/vinyl compatibility; monitor correlation meter
- **Analog Fusion**: Try "Tape" flavor + Transformer for mix bus glue; "Console" for channel strips
- **Drum Shaper**: Kick mode for punch, Snare for crack, Bus for glue; use Mojo for harmonic weight

## 🔧 Development

All plugins are single-file JSFX with embedded libraries (no external dependencies). To modify:

1. Edit the `.jsfx` files directly
2. Shared libraries are in `lib/` — changes propagate to all plugins
3. Test in REAPER's JS Development Environment (`F5` to reload)

## 📄 License

MIT License — Free for personal and commercial use.

## 🙏 Credits

Developed by **Othon Felipe (OthonMix)** — @othonmix

Inspired by: Waves S1, FabFilter Pro-Q/Pro-C/Pro-MB, SSL Bus Comp, API 2500, Vertigo VSC-2, Chandler TG1, and classic analog gear.

---

**Version 2.0** — Complete rewrite with shared architecture, modern UI, and professional features.
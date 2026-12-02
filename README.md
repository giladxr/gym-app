# Gym Floor

A phone app for logging workouts on a map of the gym. Tap a machine, log sets (kg × reps, or minutes and km for cardio), and the machine's tile gets a darker sage the more days you train on it, fully dark at 50 days.

**Live app:** https://giladxr.github.io/gym-app/ (after GitHub Pages is switched on, see below)

## Features

- Floor plan from the design pack: 16 × 10.5 m, north to the right, every machine at its measured size and place
- Exercise lists per machine, including the cable crossover's guide exercises (upper body, trunk, lower body)
- Rest countdown with presets and an automatic rest after each set, plus a workout stopwatch
- Monthly stats, a diary calendar, and a summary of each workout day that highlights the machines you used on the map
- Optional fading for machines you stop using
- Works offline, installs to the home screen, keeps data on the phone only
- Backup and restore (copy and paste, or a file)

## Install on your phone

1. Open https://giladxr.github.io/gym-app/
2. **iPhone (Safari):** Share → **Add to Home Screen**
   **Android (Chrome):** ⋮ → **Install app** (or **Add to Home screen**)

Data lives in the phone's browser storage for this site. Use **Settings → Backup** before switching phones.

## Switch on GitHub Pages (one time)

Repository **Settings → Pages → Build and deployment → Source: Deploy from a branch → Branch: `main`, folder `/ (root)` → Save**.

## Project layout

| Path | What it is |
|---|---|
| `index.html`, `sw.js` | Built app (generated, don't edit by hand) |
| `manifest.webmanifest`, `icons/` | Install metadata and app icons |
| `src/app.html` | App source: markup, styles and script |
| `src/pack-data.js` | Floor layout (metres) and icon glyphs from the design pack |
| `src/sw.js` | Service worker template (offline cache) |
| `design-pack/` | Original design pack: floor plan, icons, layout |
| `tools/build.py` | Builds `index.html` and `sw.js` from `src/` |
| `tools/make-icons.js` | Renders the app icons (needs Playwright) |

## Build

```bash
python3 tools/build.py
```

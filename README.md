# Suito Mini-HUD

A lightweight, single-file browser HUD for **FTMS Bluetooth smart trainers** (tested with the Elite Suito), designed to float as a compact always-on-top window over **fullscreen YouTube**.

## Features
- **Web Bluetooth (FTMS):** Live watts, cadence, speed (with **MAX** & **AVG** stats), and automatic gradient resistance from any GPX route.
- **Interval Mode:** 6 built-in standard workouts (*Recovery*, *Sweet Spot 2×12*, *Classic 4×4 HIIT*, *30/30 VO2 Max*, *Over-Unders*, *FTP Ramp Test*) scaled to your FTP, with color-coded block chart, block countdown, skip controls, **ERG mode** toggle (`Set Target Power`), and pure manual tracking option.
- **Virtual shifting (12 gears):** Use `Arrow Up`/`Arrow Down` or `− / +` buttons (also inside the floating Mini-HUD) to adjust trainer resistance without shifting on your bike.
- **GPX elevation profile:** Drag and drop any `.gpx` file with configurable smoothing, live rider marker, progress `%`, and hover preview.
- **Steady terrain-aware ETA:** Estimates remaining time and clock arrival time using your average power across the remaining route geometry, with smooth damping so numbers never jump wildly.
- **Start mid-route / multi-day rides:** Type a kilometer (or click the elevation profile) and press **Set start** to begin anywhere on the GPX. After exporting to Strava, **New day from here** clears time & data but keeps your position, so the next day's activity continues on the remaining part of the route (exported distances start at 0 for each activity).
- **Floating Mini-HUD:** Uses Chrome/Edge *Document Picture-in-Picture* to stay on top of fullscreen YouTube, incl. elapsed ride time.
- **Pause & resume later:** Auto-saves ride progress and trackpoints in IndexedDB (on pause, every 5s, and on window close), with a persistent resume banner and safe reset confirmation modal.
- **Strava export (`.FIT` Virtual Ride & `.TCX`):** Exports a binary Garmin `.FIT` file tagged as `cycling` + `virtual_activity` (`sub_sport = 58`) so Strava renders the route map without affecting outdoor segment leaderboards.
- **Demo mode:** Test everything with a virtual power slider without connecting a trainer.

## Run locally
Double-click `start.bat` (requires Python + Chrome/Edge). It runs `server.py`, which serves the app and lets **Open Strava Upload** open in your system default browser. Web Bluetooth requires `http://127.0.0.1` / `localhost` or `https://`.

## Host on GitHub Pages
Enable **Settings → Pages → Deploy from branch (`main`, `/root`)** on a public repo (or connect a private repo to Cloudflare Pages / Netlify) to open it directly over `https://` without running `start.bat`.

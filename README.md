# Suito Mini-HUD

Et letvægts, enkeltstående browser-HUD til **FTMS Bluetooth smart trainers** (testet på Elite Suito), bygget til at ligge som et lille altid-øverst vindue ovenpå **fuldskærms-YouTube**.

## Funktioner
- **Web Bluetooth (FTMS):** Live watt, kadence, fart og automatisk bakkemodstand ud fra GPX-ruten (justerbar *Reality Factor* 0–150%).
- **GPX-højdeprofil:** Træk enhver `.gpx`-fil ind (fx Shimanami Kaido) med udglatning, live markør og hover-preview.
- **ETA & % færdig:** Løbende estimeret resttid, ankomsttid (`kl. HH:MM`) og procentvis fremdrift på ruten.
- **Flydende Mini-HUD:** Bruger Chrome/Edge *Document Picture-in-Picture* til at poppe et lille altid-øverst overlay ud over fuldskærms-YouTube.
- **Pause & genoptag senere:** Gemmer automatisk turen i browserens IndexedDB (ved pause, hvert 5. sekund og ved lukning).
- **Strava-eksport (`.TCX`):** Downloader en `.tcx`-fil med GPS-spor, højde, distance, watt og kadence, klar til [Strava Upload](https://www.strava.com/upload/select).
- **Demo-test:** Prøv det hele med en virtuel watt-slider uden at sidde på cyklen.

## Kør lokalt
Dobbeltklik på `start.bat` (kræver Python + Chrome/Edge). Web Bluetooth virker kun på `http://127.0.0.1` / `localhost` eller `https://`.

## Kør via GitHub Pages (ingen lokal server)
Slå **Settings → Pages → Deploy from branch (`main`, `/root`)** til i dette repo – så kan du åbne appen direkte over `https://` i Chrome/Edge uden at køre `start.bat`!

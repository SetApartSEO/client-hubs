# Set-Apart Marketing – Client Location Hubs

Live: https://setapartseo.github.io/client-hubs/

Agency directory of the link hubs built for each Set-Apart Marketing client location.
No street addresses are listed, only business name, city, phone and website.

## Files
- `locations.json` – the source data: one entry per location, each with its hub links.
- `build.py` – generates `index.html`, `sitemap.xml` and `robots.txt` from `locations.json`.
- `<key>.txt` – IndexNow key file (public by design).

## Add a location
1. Add an object to `locations` in `locations.json`:
   ```json
   {
     "id": "city-brand",
     "heading": "City, ST",
     "business": "Business Name",
     "city": "City, ST",
     "phone": "(xxx) xxx-xxxx",
     "website": "https://example.com/",
     "links": [{"label": "Hub description", "url": "https://..."}]
   }
   ```
2. Run `python3 build.py`.
3. Commit and push to `main`. GitHub Pages redeploys automatically.

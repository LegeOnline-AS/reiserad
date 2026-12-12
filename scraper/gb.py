"""geoBoundaries (gbOpen, forenklet geometri) med lokal cache i .cache/gb/."""
import json
import os
import urllib.request
from pathlib import Path

# Filer i data/gb/ brukes før cache og nedlasting: kopier av eldre utgaver der
# geoBoundaries' gjeldende utgave mangler regioner vi tegner etter (se data/gb/README.md).
VENDORED = Path(__file__).resolve().parent.parent / "data" / "gb"
CACHE = Path(os.environ.get("REISERAD_CACHE", Path(__file__).resolve().parent.parent / ".cache")) / "gb"
API = "https://www.geoboundaries.org/api/current/gbOpen/{iso}/{adm}/"


def _get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "reiserad-kart/1.0"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


def load(iso, adm, vendored_ok=True):
    """Returnerer FeatureCollection for iso/ADMn (lastes ned første gang)."""
    vendored = VENDORED / f"{iso}-{adm}.geojson"
    if vendored_ok and vendored.exists():
        return json.loads(vendored.read_text())
    path = CACHE / f"{iso}-{adm}.geojson"
    if not path.exists():
        meta = json.loads(_get(API.format(iso=iso, adm=adm)))
        CACHE.mkdir(parents=True, exist_ok=True)
        path.write_bytes(_get(meta["simplifiedGeometryGeoJSON"]))
    return json.loads(path.read_text())


if __name__ == "__main__":
    import sys
    # --upstream: les geoBoundaries' gjeldende utgave direkte (uten data/gb/ og cache).
    upstream = "--upstream" in sys.argv
    for arg in (a for a in sys.argv[1:] if a != "--upstream"):
        iso, adm = arg.split("/")
        fc = (json.loads(_get(json.loads(_get(API.format(iso=iso, adm=adm)))["simplifiedGeometryGeoJSON"]))
              if upstream else load(iso, adm))
        names = sorted(f["properties"]["shapeName"] for f in fc["features"])
        print(f"{iso}/{adm} ({len(names)}):", "; ".join(names))

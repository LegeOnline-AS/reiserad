# Låste geoBoundaries-filer

`scraper/gb.py` bruker filene her i stedet for å laste ned fra geoBoundaries (gbOpen,
CC BY 4.0). De er utgavene `data/regions.json` og `data/history_regions/` er tegnet etter,
lastet ned 25.09.2026. Den gjeldende utgaven hos geoBoundaries har senere fått andre
regionnavn eller mangler regioner:

| Fil | Endring hos geoBoundaries |
|---|---|
| `COL-ADM1` | nye navn (bl.a. «Distrito Capital de Bogotá») |
| `ETH-ADM1`, `ETH-ADM2` | 11 → 6 regioner (mangler Afar, Gambela, Dire Dawa, Hareri, SNNPR) |
| `IND-ADM1` | nye skrivemåter (uten diakritiske tegn, bl.a. «Jammu & Kashmir») |
| `MMR-ADM1`, `MMR-ADM2` | mangler Chin, Kayah og tre distrikter |
| `TCD-ADM1` | nye skrivemåter (bl.a. «Hadjer Lamis», «Logone-Occidental») |
| `TZA-ADM1` | 31 regioner, swahiliske navn på Zanzibar og Pemba |

Sammenlign med `python3 scraper/gb.py --upstream ETH/ADM1`. En fil kan slettes her når
kartleggingene er oppdatert til navnene i gjeldende utgave.

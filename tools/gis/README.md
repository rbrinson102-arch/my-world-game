# Goldsboro GIS importer

## Purpose
Download public Goldsboro ArcGIS layers into auditable, raw WGS84 GeoJSON extracts. This is a read-only tool: it only issues ArcGIS Query requests and writes local files. It does not edit city packs, player data, databases, or game services.

## Requirements
- Python 3.10 or newer
- Network access to gis.goldsboronc.gov
- No third-party Python packages

## Run
From the repository root:

```bash
python tools/gis/import_arcgis.py
```

Optional:
```bash
python tools/gis/import_arcgis.py --out world/data/goldsboro-nc --layers roads
python tools/gis/import_arcgis.py --page-size 500 --pause 0.25
```

Expected local outputs:
- `world/data/goldsboro-nc/roads.geojson`
- `world/data/goldsboro-nc/buildings.geojson`
- `world/data/goldsboro-nc/manifest.json`

The output folder is intended for local review first. Do not commit raw extracts until the GIS service's redistribution terms and attribution requirements are confirmed.

## Data rules
- Roads use the city-limits centerline layer.
- Building footprints are from a county-wide service. The importer does not yet clip them to the municipal boundary; do not use the raw county-wide extract as the playable city.
- ArcGIS returns geometry in WGS84 longitude/latitude via `outSR=4326`. This is still geographic data, not local game meters.
- The next conversion stage must select a documented origin, project to local meters, clip buildings to an approved city boundary, validate topology, and write a separate derived city pack.
- No address points or parcel records are requested. Do not add private residences as player destinations.
- Each manifest reports feature count, duplicate object IDs, empty geometries, source layer, CRS, and retrieval timestamp.

## Acceptance checks
1. Both layers return the expected geometry type.
2. Pagination completes; feature IDs are unique.
3. No empty geometries.
4. Coordinates are valid longitude/latitude ranges.
5. Source attribution and licence are documented.
6. County building footprints are clipped to the city boundary before downstream use.
7. A human reviews the derived data before marking city geometry verified.

A successful download does not mean the data is game-ready or that the city is geographically verified.

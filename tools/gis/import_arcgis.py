#!/usr/bin/env python3
"""Download official Goldsboro ArcGIS layers as auditable WGS84 GeoJSON.

No third-party packages required. This tool only reads public GIS services.
It does not modify the game city pack or publish private address/parcel data.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

LAYERS = {
    "city_boundary": {
        "url": "https://gis.goldsboronc.gov/arcgis/rest/services/Municipal_Boundaries/FeatureServer/0",
        "geometry": "esriGeometryPolygon",
        "objectIdField": "OBJECTID",
        "fields": "OBJECTID,NAME,MUNITYP,MUNIAREA,LOCALFIPS,LASTUPDATE",
        "description": "Official municipal boundary layer; confirm Goldsboro feature selection before clipping",
    },
    "parks": {
        "url": "https://gis.goldsboronc.gov/arcgis/rest/services/Parks/FeatureServer/0",
        "geometry": "esriGeometryPolygon",
        "objectIdField": "OBJECTID",
        "fields": "OBJECTID,PARK_NAME",
        "description": "City of Goldsboro park polygons",
    },
    "roads": {
        "url": "https://gis.goldsboronc.gov/arcgis/rest/services/Street_Centerline_City_Limits/FeatureServer/0",
        "geometry": "esriGeometryPolyline",
        "objectIdField": "OBJECTID_12",
        "fields": "OBJECTID_12,STNAME,STREET,STTYPE,STDIR,TYPEROAD,SURFACE,SPEED,ONE_WAY,LANE,WITH_,OWNERSHIP",
        "description": "City-limits street centerlines",
    },
    "buildings": {
        "url": "https://gis.goldsboronc.gov/arcgis/rest/services/Building_Footprints/FeatureServer/0",
        "geometry": "esriGeometryPolygon",
        "objectIdField": "OBJECTID",
        "fields": "OBJECTID,BUILDING_TYPE,NUMSTORIES,BLDGHEIGHT,FEATURECODE,LASTUPDATE,OWNTYPE,SOURCE",
        "description": "Wayne County building footprints; output is clipped only if a boundary is added in a later reviewed step",
    },
}

def get_json(url: str, params: dict | None = None, timeout: int = 60) -> dict:
    full = url + (("?" + urlencode(params)) if params else "")
    req = Request(full, headers={"User-Agent": "MY-BLOCK-GIS-Importer/1.0"})
    try:
        with urlopen(req, timeout=timeout) as response:
            data = json.loads(response.read().decode("utf-8"))
    except (HTTPError, URLError, TimeoutError) as exc:
        raise RuntimeError(f"GIS request failed: {full}: {exc}") from exc
    if isinstance(data, dict) and data.get("error"):
        raise RuntimeError(f"ArcGIS error for {full}: {data['error']}")
    return data

def download_layer(name: str, config: dict, page_size: int, pause: float) -> tuple[dict, dict]:
    metadata = get_json(config["url"], {"f": "pjson"})
    if metadata.get("geometryType") != config["geometry"]:
        raise RuntimeError(
            f"{name}: expected {config['geometry']}, got {metadata.get('geometryType')}"
        )
    source_wkid = (
        metadata.get("sourceSpatialReference", {}).get("wkid")
        or metadata.get("extent", {}).get("spatialReference", {}).get("wkid")
    )
    features = []
    offset = 0
    while True:
        params = {
            "where": "1=1",
            "outFields": config["fields"],
            "returnGeometry": "true",
            "outSR": "4326",
            "f": "geojson",
            "resultOffset": offset,
            "resultRecordCount": page_size,
            "orderByFields": config["objectIdField"],
        }
        page = get_json(config["url"].rstrip("/") + "/query", params)
        batch = page.get("features", [])
        if not isinstance(batch, list):
            raise RuntimeError(f"{name}: response did not contain a GeoJSON feature list")
        features.extend(batch)
        offset += len(batch)
        if not batch or len(batch) < page_size:
            break
        time.sleep(pause)

    ids = set()
    duplicate_ids = 0
    bad_geometry = 0
    bad_coordinates = 0
    for feature in features:
        props = feature.get("properties") or {}
        oid = props.get("OBJECTID_12", props.get("OBJECTID"))
        if oid is not None:
            if oid in ids:
                duplicate_ids += 1
            ids.add(oid)
        geom = feature.get("geometry")
        if not geom or not geom.get("coordinates"):
            bad_geometry += 1
            continue
        def check_coords(value):
            if not isinstance(value, (list, tuple)) or not value:
                return False
            if isinstance(value[0], (int, float)) and not isinstance(value[0], bool):
                if len(value) < 2 or not isinstance(value[1], (int, float)) or isinstance(value[1], bool):
                    return False
                lon, lat = value[0], value[1]
                return math.isfinite(lon) and math.isfinite(lat) and -180 <= lon <= 180 and -90 <= lat <= 90
            return all(check_coords(item) for item in value)
        if not check_coords(geom["coordinates"]):
            bad_coordinates += 1

    fc = {
        "type": "FeatureCollection",
        "name": f"goldsboro_{name}",
        "crs": {"type": "name", "properties": {"name": "urn:ogc:def:crs:OGC:1.3:CRS84"}},
        "features": features,
    }
    report = {
        "layer": name,
        "description": config["description"],
        "sourceUrl": config["url"],
        "sourceGeometryType": metadata.get("geometryType"),
        "sourceSpatialReferenceWkid": source_wkid,
        "requestedOutputCrs": "WGS84 longitude/latitude (EPSG:4326)",
        "featureCount": len(features),
        "uniqueObjectIdCount": len(ids),
        "duplicateObjectIdCount": duplicate_ids,
        "emptyGeometryCount": bad_geometry,
        "invalidCoordinateCount": bad_coordinates,
        "maxRecordCount": metadata.get("maxRecordCount"),
        "retrievedAt": datetime.now(timezone.utc).isoformat(),
        "status": "review-required",
        "notes": [
            "Raw source extract only; not yet transformed into local game coordinates.",
            "Confirm source licence/attribution before redistribution.",
            "Building footprints cover the service extent; clip to approved city boundary before game use.",
            "Do not derive player destinations from address or parcel datasets.",
        ],
    }
    return fc, report

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default="world/data/goldsboro-nc", help="Output directory")
    parser.add_argument("--page-size", type=int, default=1000)
    parser.add_argument("--pause", type=float, default=0.15)
    parser.add_argument("--layers", nargs="+", choices=sorted(LAYERS), default=["city_boundary", "roads", "buildings", "parks"])
    args = parser.parse_args()
    if not 1 <= args.page_size <= 4000:
        parser.error("--page-size must be between 1 and 4000")
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    reports = []
    for name in args.layers:
        print(f"Downloading {name}...", flush=True)
        fc, report = download_layer(name, LAYERS[name], args.page_size, args.pause)
        target = out / f"{name}.geojson"
        target.write_text(json.dumps(fc, separators=(",", ":")), encoding="utf-8")
        reports.append(report)
        print(f"{name}: {report['featureCount']} features -> {target}", flush=True)
    manifest = {
        "project": "MY BLOCK",
        "cityId": "goldsboro-nc",
        "status": "raw-gis-extract-review-required",
        "retrievedAt": datetime.now(timezone.utc).isoformat(),
        "layers": reports,
    }
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(json.dumps({r["layer"]: {k: r[k] for k in ("featureCount", "duplicateObjectIdCount", "emptyGeometryCount", "invalidCoordinateCount")} for r in reports}, indent=2))
    return 0 if all(r["emptyGeometryCount"] == 0 and r["invalidCoordinateCount"] == 0 and r["duplicateObjectIdCount"] == 0 for r in reports) else 2

if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)

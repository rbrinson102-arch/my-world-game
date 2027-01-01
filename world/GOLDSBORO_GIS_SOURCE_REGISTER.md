# Goldsboro GIS Source Register
Updated: 2027-01-01
Stage: 6 — Proof
Status: Source discovery verified; geometry extraction and licensing review remain open.

## Preferred official sources

| Dataset | Official service | Relevant layer | Known properties | Use |
|---|---|---:|---|---|
| City street centerlines | [Street_Centerline_City_Limits FeatureServer](https://gis.goldsboronc.gov/arcgis/rest/services/Street_Centerline_City_Limits/FeatureServer/0) | 0 | Polyline; spatial reference WKID 2264 / 102719; feet; fields include STNAME, STREET, TYPEROAD, SPEED, ONE_WAY, LANE, WITH_ and geometry. | Primary in-city street graph and labels. |
| County street centerlines | [Street_Centerline_County MapServer](https://gis.goldsboronc.gov/arcgis/rest/services/Street_Centerline_County/MapServer/0) | 0 | Polyline; WKID 2264; includes STNAME and road attributes. | Context beyond city limits; clip to approved playable boundary. |
| Building footprints | [Building_Footprints FeatureServer](https://gis.goldsboronc.gov/arcgis/rest/services/Building_Footprints/FeatureServer/0) | 0 | Polygon; Wayne County buildings; WKID 2264; feet; fields include BUILDING_TYPE, NUMSTORIES, BLDGHEIGHT, FEATURECODE, LASTUPDATE and source metadata. | Actual building footprint placement; height/story fields where populated. |
| City/ETJ/historic boundary and related layers | [Energov_Map FeatureServer](https://gis.goldsboronc.gov/arcgis/rest/services/Energov/Energov_Map/FeatureServer) | 1 historic district; 2 ETJ; 4 buildings; 5 municipal boundaries | WKID 2264; feet; polygon layers. | Boundary and historic district validation. |
| Parks and recreation | [Park_and_Recreation_Locations service](https://gis.goldsboronc.gov/arcgis/rest/services/Park_and_Recreation_Locations/FeatureServer) | Confirm layer index from service metadata | Official city GIS service listed in REST directory. | Park and recreation point/area inventory. |
| Powell Bill streets | [Powell_Bill MapServer](https://gis.goldsboronc.gov/arcgis/rest/services/Powell_Bill/MapServer) | 0 dirt/undeveloped; 1 city/DOT/railroad | Official city street classification service. | Cross-check road ownership/classification, not sole street geometry. |
| Permit basemap | [Inspections Basemap MapServer](https://gis.goldsboronc.gov/arcgis/rest/services/Inspections/Basemap_EG_24/MapServer) | 1 address points; 3 street names; 4 building footprints; 7 pavement; 11–13 county centerlines; 14 city limits | Official city map service, WKID 2264, feet. | Cross-check and visual validation. |

## Extraction rules
1. Use the City Limits street centerline layer as the primary street graph for the city. County centerlines are context only.
2. Query features in manageable batches; honor maxRecordCount and pagination. Request only required attributes and geometry.
3. Request GeoJSON in WGS84 where supported, or transform from WKID 2264. WKID 2264 is a projected coordinate system in US survey feet; convert to a local metric game origin only after projection validation.
4. Use a stable origin and transform. Keep source coordinates and original attributes in the source archive; derive local game coordinates in a separate build artifact.
5. Clip public building footprints to the approved city/playable boundary. Do not turn parcel/address data into private residential destinations.
6. Preserve source URL, retrieval date, layer ID, query parameters, attribution/copyright, source version/date if available, feature count, and checksum.
7. Inspect the data for null/duplicate geometries, invalid polygons, disconnected road segments, topology gaps, outliers, and coordinate transformation errors.
8. Do not infer neighborhood boundaries (including Webtown) from a street name or anecdote. Require official/historic map evidence and mark confidence.
9. Before redistributing raw GIS data in the public repository, confirm service terms/licence and attribution requirements. If uncertain, keep raw extracts out of the public repo and publish only permitted derived data with attribution.

## Verified discovery findings
- City street layer is a polyline feature layer with city-limits scope and fields suitable for road names, types, speed, direction and lane metadata. The REST layer advertises GeoJSON query support and WKID 2264 / 102719. Source: [City street layer](https://gis.goldsboronc.gov/arcgis/rest/services/Street_Centerline_City_Limits/FeatureServer/0).
- Official building footprint service describes Wayne County building footprints and reports WKID 2264 with feet as units. Source: [Building footprints service](https://gis.goldsboronc.gov/arcgis/rest/services/Building_Footprints/FeatureServer).
- Official Energov service exposes historic district, ETJ, building footprints and municipal boundaries. Source: [Energov service](https://gis.goldsboronc.gov/arcgis/rest/services/Energov/Energov_Map/FeatureServer).
- Official REST service directory lists Street_Centerline_City_Limits, Street_Centerline_County, Building_Footprints, Park_and_Recreation_Locations, Parks, Powell_Bill_Streets, and related layers. Source: [Goldsboro GIS REST directory](https://gis.goldsboronc.gov/arcgis/rest/services).

## Open work
- Extract and validate actual road geometry and feature counts.
- Confirm layer indices/attributes for parks, school sites, and civic facilities.
- Confirm city boundary and use it as the clip polygon.
- Verify source terms before committing extracted datasets.
- Build a reproducible GIS-to-city-pack conversion script and validation report.
- No actual geometry has been imported into MY BLOCK yet. Existing Goldsboro city pack remains research status; do not call the map geographically accurate until this work is complete.

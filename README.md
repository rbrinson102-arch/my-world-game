# MY BLOCK

MY BLOCK is an evolving multiplayer open-world game project. The active 3D prototype is a separate build from the legacy top-down game.

## Play

- 3D prototype: https://rbrinson102-arch.github.io/my-world-game/3d/
- Legacy build: https://rbrinson102-arch.github.io/my-world-game/

## Project direction

Goldsboro, North Carolina is the first city and proof environment. The game is designed to expand city by city across the United States and internationally. The first city must be built from verified geographic data, with accurate roads, neighborhoods, schools, parks, landmarks, and distinct architecture.

## Production documents

- [Master Game Direction and Astra Handoff](DESIGN/MASTER_GAME_DIRECTION.md)
- [Agent Operating Model](DESIGN/AGENT_OPERATING_MODEL.md)
- [Goldsboro GIS Source Register](world/GOLDSBORO_GIS_SOURCE_REGISTER.md)
- [GIS Importer Guide](tools/gis/README.md)
- [GIS Importer Script](tools/gis/import_arcgis.py)
- [City Pack Schema](world/city-pack.schema.json)
- [Goldsboro City Pack — research status](world/cities/goldsboro-nc.json)

## Current status

The 3D prototype has movement, vehicles, character customization, local saves, missions, courier contracts, businesses, police behavior, pedestrians, traffic, weather, mobile controls, and development diagnostics. The current city scene still contains a generic procedural grid; verified Goldsboro GIS geometry and landmark-specific assets are not yet integrated. This is a development prototype, not a production release.

## Development rules

- Preserve working gameplay and existing player data.
- Treat the master game direction as the current product brief.
- Use verifiable sources and record source attribution for geographic data.
- Do not expose private residences or personal location information.
- Validate changes and verify the exact deployment commit before claiming a release is live.

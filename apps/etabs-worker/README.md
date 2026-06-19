# ETABS Worker

This worker is responsible for creating ETABS models, running analysis, and extracting results through the ETABS API.

Run this service on Windows with ETABS installed. The normal Docker Compose stack does not run the real ETABS worker because ETABS COM automation depends on a Windows desktop/server environment and a licensed ETABS installation.

The first implementation should provide two adapters:

- `mock`: returns deterministic job responses for frontend and backend development.
- `real`: connects to ETABS through COM automation using `pywin32`.

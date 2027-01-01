# Reader map

Made with Natural Earth. Its [terms of use](https://www.naturalearthdata.com/about/terms-of-use/) place the vector data in the public domain and permit modification and redistribution without permission.

## Sources

Both layers use WGS 84 geographic coordinates at 1:110,000,000 scale. Versions come from the `.VERSION.txt` files in the downloaded archives.

- **G01** — [Physical land](https://www.naturalearthdata.com/downloads/110m-physical-vectors/), [ZIP](https://naturalearth.s3.amazonaws.com/110m_physical/ne_110m_land.zip), version 4.1.0. The catalogue lists 4.0.0. SHA-256 `1926c621afd6ac67c3f36639bb1236134a48d82226dc675d3e3df53d02d2a3de`.
- **G02** — [Admin 0 countries](https://www.naturalearthdata.com/downloads/110m-cultural-vectors/110m-admin-0-countries/), [ZIP](https://naturalearth.s3.amazonaws.com/110m_cultural/ne_110m_admin_0_countries.zip), version 5.1.1. SHA-256 `0f243aeac8ac6cf26f0417285b0bd33ac47f1b5bdb719fd3e0df37d03ea37110`.

## Display and interpretation

In `geography.json`, `land` contains the G01 rings as an SVG path. Use `viewBox="0 0 360 180"` and `fill-rule="evenodd"`. The equirectangular projection uses `x = longitude + 180` and `y = 90 − latitude`. Each ring closes separately. The bottom edge closes Antarctica at the South Pole. Coordinates are rounded to two decimals and consecutive duplicates are removed.

The `countries` keys come from `countries_modern` in published project metadata. Each pair gives the G02 label position `[LABEL_X, LABEL_Y]` in degrees of longitude and latitude, rounded to two decimals. The builder matches the `ADMIN` field, using three name equivalents for Côte d’Ivoire, Tanzania and the United States. It checks each rounded point against its country polygon and the projected land rings.

These approximate positions help readers browse by present-day country. The scale generalizes coastlines and omits some small islands. The markers carry no claims about event locations, historical boundaries, sovereignty or political control.

## Rebuild offline

With Python, PyYAML, `pyshp`, and `shapely` installed (if missing globally, install them into a temporary virtual environment such as `/tmp/hh-geo-venv` for the rebuild), run from the repository root with the two local ZIP paths in source order.

```sh
python3 reader/build_geography.py land.zip countries.zip
python3 scripts/build_catalog.py --check
```

When adding a study, run the generator after placing its metadata under `projects/`. Both the catalog and the reader check coverage. If a name differs between the metadata and G02, verify the correspondence before adding it to `ADMIN_NAMES`. Check the archive hashes above and inspect the diff to confirm that existing coordinates and the land layer have not changed unexpectedly.

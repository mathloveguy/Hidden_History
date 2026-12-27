"""Build geography.json offline from two local Natural Earth ZIP files."""

import argparse
import json
from pathlib import Path

import shapefile
import yaml
from shapely.geometry import Point, Polygon, shape


ROOT = Path(__file__).resolve().parents[1]
ADMIN_NAMES = {
    "Côte d’Ivoire": "Ivory Coast",
    "Tanzania": "United Republic of Tanzania",
    "United States": "United States of America",
}


def land_path(land):
    paths = []
    polygons = []
    for feature in land.iterShapes():
        ends = [*feature.parts[1:], len(feature.points)]
        for start, end in zip(feature.parts, ends):
            ring = feature.points[start:end]
            if ring[0] != ring[-1]:
                raise ValueError("Open land ring")
            points = []
            for lon, lat in ring[:-1]:
                point = (round(lon + 180, 2), round(90 - lat, 2))
                if not points or points[-1] != point:
                    points.append(point)
            for (x, y), (next_x, next_y) in zip(points, points[1:] + points[:1]):
                if abs(x - next_x) > 180 and (y, next_y) != (180, 180):
                    raise ValueError("Unexpected antimeridian crossing")
            polygons.append(Polygon(points))
            coordinates = [f"{x:g} {y:g}" for x, y in points]
            paths.append("M" + coordinates[0] + "L" + " ".join(coordinates[1:]) + "Z")
    return "".join(paths), polygons


def country_labels(admin, polygons):
    names = set()
    for meta in (ROOT / "projects").glob("*/meta.yaml"):
        names.update(yaml.safe_load(meta.read_text(encoding="utf-8"))["countries_modern"])
    records = {item.record.ADMIN: item for item in admin.iterShapeRecords()}
    labels = {}
    for name in sorted(names):
        item = records[ADMIN_NAMES.get(name, name)]
        lon = round(item.record.LABEL_X, 2)
        lat = round(item.record.LABEL_Y, 2)
        if not shape(item.shape.__geo_interface__).contains(Point(lon, lat)):
            raise ValueError(f"Label outside country polygon for {name}")
        point = Point(lon + 180, 90 - lat)
        if sum(polygon.contains(point) for polygon in polygons) % 2 == 0:
            raise ValueError(f"Label outside rendered land for {name}")
        labels[name] = [lon, lat]
    return labels


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("land_zip")
    parser.add_argument("countries_zip")
    args = parser.parse_args()
    path, rings = land_path(shapefile.Reader(args.land_zip))
    countries = country_labels(shapefile.Reader(args.countries_zip), rings)
    output = json.dumps({"land": path, "countries": countries}, ensure_ascii=False, separators=(",", ":"))
    Path(__file__).with_name("geography.json").write_text(output + "\n", encoding="utf-8")

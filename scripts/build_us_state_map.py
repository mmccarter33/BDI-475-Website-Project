#!/usr/bin/env python3
"""Build a standalone SVG state map from the bundled us-atlas topology."""

import json
import math
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "assets" / "us-atlas-states-10m.json"
OUTPUT = ROOT / "assets" / "us-state-boundaries.svg"


def albers(lon, lat):
    phi = math.radians(lat)
    lam = math.radians(lon + 96)
    p1 = math.radians(29.5)
    p2 = math.radians(45.5)
    p0 = math.radians(37.5)
    n = (math.sin(p1) + math.sin(p2)) / 2
    c = math.cos(p1) ** 2 + 2 * n * math.sin(p1)
    rho = math.sqrt(c - 2 * n * math.sin(phi)) / n
    rho0 = math.sqrt(c - 2 * n * math.sin(p0)) / n
    return rho * math.sin(n * lam), rho0 - rho * math.cos(n * lam)


def screen_point(lon, lat, fips):
    if fips == "02":
        return 16 + (lon + 180) * 1.6, 439 - (lat - 50) * 2.7
    if fips == "15":
        return 89 + (lon + 161) * 6, 439 - (lat - 18) * 6
    x, y = albers(lon, lat)
    return 125 + (x + 0.3689) * 900, 20 + (0.2459 - y) * 900


def simplify(points, tolerance=0.55):
    if len(points) <= 4:
        return points
    first, last = points[0], points[-1]
    dx, dy = last[0] - first[0], last[1] - first[1]
    denom = dx * dx + dy * dy
    farthest = (0, 0)
    for index in range(1, len(points) - 1):
        point = points[index]
        if denom:
            t = ((point[0] - first[0]) * dx + (point[1] - first[1]) * dy) / denom
            t = max(0, min(1, t))
            distance = math.hypot(point[0] - first[0] - t * dx, point[1] - first[1] - t * dy)
        else:
            distance = math.hypot(point[0] - first[0], point[1] - first[1])
        if distance > farthest[1]:
            farthest = (index, distance)
    if farthest[1] > tolerance:
        left = simplify(points[: farthest[0] + 1], tolerance)
        right = simplify(points[farthest[0] :], tolerance)
        return left[:-1] + right
    return [first, last]


def main():
    topology = json.loads(SOURCE.read_text())
    transform = topology["transform"]
    scale = transform["scale"]
    translate = transform["translate"]
    decoded = []
    for arc in topology["arcs"]:
        x = y = 0
        coordinates = []
        for dx, dy in arc:
            x += dx
            y += dy
            coordinates.append((x * scale[0] + translate[0], y * scale[1] + translate[1]))
        decoded.append(coordinates)

    def ring_coordinates(arc_ids, fips):
        coordinates = []
        for arc_id in arc_ids:
            arc = decoded[arc_id] if arc_id >= 0 else list(reversed(decoded[~arc_id]))
            if coordinates and arc and coordinates[-1] == arc[0]:
                coordinates.extend(arc[1:])
            else:
                coordinates.extend(arc)
        projected = [screen_point(lon, lat, fips) for lon, lat in coordinates]
        if projected and projected[0] != projected[-1]:
            projected.append(projected[0])
        return simplify(projected)

    pieces = []
    for geometry in topology["objects"]["states"]["geometries"]:
        fips = str(geometry.get("id", "")).zfill(2)
        if not fips.isdigit() or not (1 <= int(fips) <= 56):
            continue
        # The contiguous states use Albers USA; Alaska and Hawaii are standard map insets.
        polygons = geometry["arcs"] if geometry["type"] == "MultiPolygon" else [geometry["arcs"]]
        for polygon in polygons:
            for ring in polygon:
                points = ring_coordinates(ring, fips)
                if len(points) < 4:
                    continue
                path = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in points) + " Z"
                pieces.append(f'<path class="state-shape" data-fips="{fips}" d="{path}"/>')

    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 470" role="img" aria-label="Map of the United States with state boundaries">
  <!-- Boundary data: us-atlas v3 states-10m, derived from U.S. Census Bureau cartographic boundaries. -->
""" + "\n".join(pieces) + "\n</svg>\n"
    OUTPUT.write_text(svg)
    print(f"Wrote {OUTPUT.relative_to(ROOT)} ({len(pieces)} state shapes)")


if __name__ == "__main__":
    main()

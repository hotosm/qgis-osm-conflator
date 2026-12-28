"""The extraction dialog.

data/york_buildings.geojson is a Postpass response cut down to three buildings,
(c) OpenStreetMap contributors, ODbL.
"""

import json
from pathlib import Path

import pytest
from qgis.core import QgsProject

from osm_conflator.dialog import OSMConflatorDialog
from osm_conflator.postpass.client import PostpassClient

YORK_BUILDINGS = Path(__file__).parent / "data" / "york_buildings.geojson"


@pytest.fixture
def load_response(iface, monkeypatch):
    """Run the dialog against a canned response and return (status, layers)."""

    def run(response):
        monkeypatch.setattr(PostpassClient, "run_sql", lambda self, sql: response)
        dialog = OSMConflatorDialog(iface)
        dialog.bboxEdit.setText("-1.095,53.953,-1.089,53.956")
        dialog.runButton.click()
        layers = {
            layer.name(): layer for layer in QgsProject.instance().mapLayers().values()
        }
        return dialog.statusLabel.text(), layers

    yield run
    QgsProject.instance().clear()


def test_default_endpoint_is_the_documented_one(iface):
    """The older /api/0.2/ URL redirects, which urllib refuses to follow for POST."""
    dialog = OSMConflatorDialog(iface)
    endpoint = dialog.endpointEdit.text()

    # From https://github.com/woodpeck/postpass#llm
    assert endpoint == "https://postpass.geofabrik.de/api/interpreter"


def test_nodes_and_areas_load_as_separate_layers(load_response):
    """One building node must not turn the building areas into a point layer."""
    _, layers = load_response(json.loads(YORK_BUILDINGS.read_text()))

    points = layers["postpass_pointpolygon building (Point)"]
    areas = layers["postpass_pointpolygon building (Polygon)"]
    assert [f["osm_id"] for f in points.getFeatures()] == [27402368]
    assert {(f["osm_type"], f["osm_id"]) for f in areas.getFeatures()} == {
        ("W", 60892882),
        ("R", 18305998),
    }


def test_unreadable_response_is_reported(load_response):
    """A JSON object that is not GeoJSON adds no layer."""
    status, layers = load_response({"error": "try later"})

    assert status == "Loaded layer from Postpass response is not valid."
    assert layers == {}

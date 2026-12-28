"""The extraction dialog."""

from osm_conflator.dialog import OSMConflatorDialog


def test_default_endpoint_is_the_documented_one(iface):
    """The older /api/0.2/ URL redirects, which urllib refuses to follow for POST."""
    dialog = OSMConflatorDialog(iface)
    endpoint = dialog.endpointEdit.text()

    # From https://github.com/woodpeck/postpass#llm
    assert endpoint == "https://postpass.geofabrik.de/api/interpreter"

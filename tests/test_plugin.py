"""Loading the plugin and opening its dialog."""

import configparser
from pathlib import Path

from qgis.PyQt.QtCore import QTimer
from qgis.PyQt.QtWidgets import QApplication

import osm_conflator


def test_extraction_dialog_opens(iface):
    """Running the action shows the dialog until the user closes it."""
    plugin = osm_conflator.classFactory(iface)
    opened = []

    def close_dialog():
        dialog = QApplication.activeModalWidget()
        opened.append(type(dialog).__name__)
        dialog.reject()

    timer = QTimer()
    timer.setSingleShot(True)
    timer.timeout.connect(close_dialog)
    timer.start(0)
    plugin.run()

    assert opened == ["OSMConflatorDialog"]


def test_metadata_icon_exists():
    """The plugin manager looks for the icon named in metadata.txt."""
    plugin_dir = Path(osm_conflator.__file__).parent
    metadata = configparser.ConfigParser()
    metadata.read(plugin_dir / "metadata.txt")

    assert (plugin_dir / metadata["general"]["icon"]).is_file()

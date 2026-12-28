"""Loading the plugin and opening its dialog."""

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

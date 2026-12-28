"""Shared fixtures. Run these with the Python that ships with QGIS."""

import os
from unittest.mock import Mock

import pytest
from qgis.core import QgsApplication
from qgis.PyQt.QtWidgets import QMainWindow


@pytest.fixture(scope="session", autouse=True)
def qgis_app():
    """Start QGIS without a display."""
    os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
    app = QgsApplication([], True)
    app.initQgis()
    yield app
    app.exitQgis()


@pytest.fixture
def iface():
    """Stand in for the QGIS interface."""
    return Mock(mainWindow=Mock(return_value=QMainWindow()))

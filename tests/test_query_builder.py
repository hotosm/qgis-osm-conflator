"""SQL sent to Postpass."""

import pytest

from osm_conflator.postpass.client import PostpassClient
from osm_conflator.postpass.query_builder import build_simple_query, create_tag_filter

BBOX = (-1.095, 53.953, -1.089, 53.956)


@pytest.mark.parametrize(
    ("key", "values", "expected"),
    [
        ("name", ["St John's"], "tags->>'name' = 'St John''s'"),
        ("name", ["Côte d'Or", "York"], "tags->>'name' IN ('Côte d''Or', 'York')"),
        ("it's", [], "tags ? 'it''s'"),
    ],
)
def test_tag_filter_escapes_quotes(key, values, expected):
    """A quote in a tag must not end the SQL string early."""
    assert create_tag_filter(key, values) == expected


def test_extract_buildings_accepts_any_building_value(monkeypatch):
    """building=house and building=school are buildings too, not just yes."""
    sent = []
    monkeypatch.setattr(PostpassClient, "run_sql", lambda self, sql: sent.append(sql))

    PostpassClient().extract_buildings(BBOX)

    assert sent[0].endswith("AND tags ? 'building'")


def test_query_selects_osm_type():
    """Ids are only unique per type: node 5 and way 5 are different objects."""
    sql = build_simple_query(table="postpass_polygon", bbox=BBOX)

    assert sql.startswith("SELECT osm_type, osm_id, tags, geom FROM postpass_polygon")

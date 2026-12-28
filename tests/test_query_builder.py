"""SQL sent to Postpass."""

import pytest

from osm_conflator.postpass.query_builder import create_tag_filter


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

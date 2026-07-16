from app.parser import parse_markdown


def test_parser():

    nodes = parse_markdown(
        "data/ct200_manual.md"
    )

    assert len(nodes) > 0

    assert nodes[0]["heading"] != ""

    assert nodes[0]["content_hash"] != ""
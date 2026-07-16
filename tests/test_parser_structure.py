from app.parser import parse_markdown


def test_parent_child_relationships():

    nodes = parse_markdown(
        "data/ct200_manual.md"
    )

    # There should be at least one root node
    root_nodes = [
        node for node in nodes
        if node["parent_id"] is None
    ]

    assert len(root_nodes) > 0

    # Every non-root node should have a parent
    for node in nodes:
        if node["parent_id"] is not None:
            parent = next(
                (
                    n
                    for n in nodes
                    if n["id"] == node["parent_id"]
                ),
                None
            )

            assert parent is not None

            # Child level should always be deeper than parent
            assert node["level"] > parent["level"]
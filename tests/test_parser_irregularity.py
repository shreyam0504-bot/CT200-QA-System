import tempfile
import os

from app.parser import parse_markdown


def test_irregular_heading_structure():

    markdown = """
## Device

Device description

### Battery

Battery information

#### Charging

Charging information

### Safety

Safety information
"""

    with tempfile.NamedTemporaryFile(
        mode="w",
        suffix=".md",
        delete=False,
        encoding="utf-8"
    ) as temp:

        temp.write(markdown)

        file_name = temp.name

    try:

        nodes = parse_markdown(file_name)

        # Expected nodes
        assert len(nodes) == 4

        # Device
        assert nodes[0]["heading"] == "Device"
        assert nodes[0]["parent_id"] is None

        # Battery -> Device
        assert nodes[1]["heading"] == "Battery"
        assert nodes[1]["parent_id"] == nodes[0]["id"]

        # Charging -> Battery
        assert nodes[2]["heading"] == "Charging"
        assert nodes[2]["parent_id"] == nodes[1]["id"]

        # Safety -> Device
        assert nodes[3]["heading"] == "Safety"
        assert nodes[3]["parent_id"] == nodes[0]["id"]

    finally:
        os.remove(file_name)
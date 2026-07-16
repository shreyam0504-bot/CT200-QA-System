from app.parser import parse_markdown


def compare_versions(old_file, new_file):
    """
    Compare two markdown files and find
    Added, Removed and Modified sections.
    """

    old_nodes = parse_markdown(old_file)
    new_nodes = parse_markdown(new_file)

    old_map = {
        node["heading"]: node
        for node in old_nodes
    }

    new_map = {
        node["heading"]: node
        for node in new_nodes
    }

    added = []
    removed = []
    modified = []

    # Added & Modified
    for heading in new_map:

        if heading not in old_map:

            added.append(heading)

        elif (
            new_map[heading]["content_hash"]
            != old_map[heading]["content_hash"]
        ):

            modified.append(heading)

    # Removed
    for heading in old_map:

        if heading not in new_map:

            removed.append(heading)

    return {
        "added": added,
        "removed": removed,
        "modified": modified
    }


if __name__ == "__main__":

    result = compare_versions(
        "data/ct200_manual.md",
        "data/ct200_manual_v2.md"
    )

    print("\n===== Version Comparison =====\n")

    print("Added Sections")
    print(result["added"])

    print()

    print("Removed Sections")
    print(result["removed"])

    print()

    print("Modified Sections")
    print(result["modified"])
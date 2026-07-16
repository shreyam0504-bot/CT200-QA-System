from app.versioning import compare_versions


def test_versioning():

    result = compare_versions(
        "data/ct200_manual.md",
        "data/ct200_manual_v2.md"
    )

    assert "added" in result

    assert "modified" in result
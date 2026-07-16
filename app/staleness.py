from app.versioning import compare_versions


def check_stale_generations():

    result = compare_versions(
        "data/ct200_manual.md",
        "data/ct200_manual_v2.md"
    )

    stale_sections = result["modified"] + result["removed"]

    return {
        "stale": stale_sections,
        "added": result["added"]
    }


if __name__ == "__main__":

    report = check_stale_generations()

    print("\n====== STALENESS REPORT ======\n")

    print("STALE TEST CASES")

    for section in report["stale"]:
        print(f"• {section}")

    print("\nNEW SECTIONS")

    for section in report["added"]:
        print(f"• {section}")
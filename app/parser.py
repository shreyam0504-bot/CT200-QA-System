import hashlib
import re


def generate_hash(text: str):
    """
    Generate SHA256 hash of a section's content.
    """
    return hashlib.sha256(
        text.encode("utf-8")
    ).hexdigest()


def parse_markdown(file_path):
    """
    Parses a markdown document into a hierarchical tree.
    """

    with open(file_path, "r", encoding="utf-8") as file:
        lines = file.readlines()

    nodes = []

    stack = []

    current_node = None

    heading_pattern = r"^(#{2,6})\s+(.*)"

    node_id = 1

    for line in lines:

        line = line.rstrip()

        # Ignore HTML comments
        if line.startswith("<!--"):
            continue

        match = re.match(heading_pattern, line)

        if match:

            # Save previous node
            if current_node:

                current_node["body"] = current_node["body"].strip()

                current_node["content_hash"] = generate_hash(
                    current_node["body"]
                )

                nodes.append(current_node)

            hashes = match.group(1)

            heading = match.group(2).strip()

            level = len(hashes)

            while stack and stack[-1]["level"] >= level:
                stack.pop()

            parent = stack[-1]["id"] if stack else None

            current_node = {
                "id": node_id,
                "heading": heading,
                "level": level,
                "parent_id": parent,
                "body": "",
                "content_hash": ""
            }

            stack.append(current_node)

            node_id += 1

        else:

            if current_node:

                current_node["body"] += line + "\n"

    if current_node:

        current_node["body"] = current_node["body"].strip()

        current_node["content_hash"] = generate_hash(
            current_node["body"]
        )

        nodes.append(current_node)

    return nodes


def print_tree(nodes):

    for node in nodes:

        indent = "    " * (node["level"] - 2)

        print(
            f"{indent}- {node['heading']}"
        )


if __name__ == "__main__":

    nodes = parse_markdown(
        "data/ct200_manual.md"
    )

    print(f"\nTotal Nodes : {len(nodes)}\n")

    print_tree(nodes)
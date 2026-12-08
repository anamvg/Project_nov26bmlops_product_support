def chunk_webhook_section(document: dict) -> list[dict]:
    """
    Split the webhook section into heading-based chunks.
    """

    lines = document["content"].splitlines()

    chunks = []
    current_section = None
    section_name = None
    current_content = []

    for line in lines:

        if line.startswith("### Webhooks"):
            current_section = "Webhooks"
            continue

        if current_section == "Webhooks":

            if line.startswith("#### "):

                if current_content and section_name:
                    chunks.append({
                        "source": document["source"],
                        "section": f"Webhooks > {section_name}",
                        "content": "\n".join(current_content).strip(),
                    })

                section_name = line.replace("#### ", "")
                current_content = []

            elif line.startswith("## "):
                break

            else:
                current_content.append(line)

    if current_content and section_name:
        chunks.append({
            "source": document["source"],
            "section": f"Webhooks > {section_name}",
            "content": "\n".join(current_content).strip(),
        })

    return chunks
def chunk_document(document: dict) -> list[dict]:
    """
    Split a Markdown document into heading-based chunks.
    """

    lines = document["content"].splitlines()

    chunks = []
    heading_stack = []
    current_content = []

    in_code_block = False

    for line in lines:

        # Detect the beginning and end of fenced code blocks.
        if line.startswith("```"):
            in_code_block = not in_code_block
            current_content.append(line)
            continue

        # Headings inside code blocks are ordinary text.
        if in_code_block:
            current_content.append(line)
            continue

        # Detect Markdown headings.
        if line.startswith("#"):

            heading_level = len(line) - len(line.lstrip("#"))
            heading_text = line[heading_level:].strip()

            # A Markdown heading must have a space after the hashes.
            valid_heading = (
                heading_text
                and heading_level <= 6
                and line[heading_level:heading_level + 1].isspace()
            )

            if valid_heading:

                
                # First, save content under the previous heading.
                if "\n".join(current_content).strip() and heading_stack:

                    chunks.append({
                        "source": document["source"],
                        "section": " > ".join(
                            heading for _, heading in heading_stack
                        ),
                        "content": "\n".join(
                            current_content
                        ).strip(),
                    })

                current_content = []

                # Then remove headings at the same or deeper level.
                while (
                    heading_stack
                    and heading_stack[-1][0] >= heading_level
                ):
                    heading_stack.pop()

                # Finally, add the new heading.
                heading_stack.append(
                    (heading_level, heading_text)
                )

                continue

        # Collect ordinary document content.
        current_content.append(line)

    # Save the final section after processing all lines.
    if "\n".join(current_content).strip() and heading_stack:


        chunks.append({
            "source": document["source"],
            "section": " > ".join(
                heading for _, heading in heading_stack
            ),
            "content": "\n".join(
                current_content
            ).strip(),
        })

    return chunks


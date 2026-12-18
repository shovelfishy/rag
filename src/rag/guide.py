"""Read the HC guide as self-contained Markdown sections."""

import re
from pathlib import Path

from langchain_core.documents import Document

GUIDE = Path(__file__).parents[1] / "documents" / "minerva-hc-guide.md"


def split_guide(text: str) -> list[Document]:
    """Keep each HC and its examples, pitfalls and reflections together."""
    headings = list(re.finditer(r"^(#{1,3}) (.+)$", text, re.MULTILINE))
    chunks = []
    course = None
    sections = set()
    for i, heading in enumerate(headings):
        level, section = heading.groups()
        end = headings[i + 1].start() if i + 1 < len(headings) else len(text)
        passage = text[heading.start() : end].rstrip()
        if level == "##":
            # The four course headings are containers with no body of their own.
            if passage == heading.group():
                course = section
                continue
            course = None

        url = None
        if level == "###":
            link = re.search(
                r"\((https://my\.minerva\.edu/academics/hc-resources/"
                r"hc-handbook/[^)]+)\)",
                passage,
            )
            if not (course and section.startswith("#") and link):
                raise ValueError(
                    f"Incomplete HC section {section} in {GUIDE.name}"
                )
            url = link[1]
        if section in sections:
            raise ValueError(f"Duplicate section {section} in {GUIDE.name}")
        sections.add(section)
        chunks.append(
            Document(
                page_content=passage,
                metadata={
                    "document": GUIDE.name,
                    "start_index": heading.start(),
                    "section": section,
                    "course": course,
                    "handbook_url": url,
                },
            )
        )
    if not chunks:
        raise ValueError(f"No sections found in {GUIDE.name}")
    return chunks


def related_sections(passage: str) -> list[str]:
    """Use only explicit related-HC links, never the evaluation references."""
    for line in passage.splitlines():
        if line.startswith("- **Related HCs**"):
            return re.findall(r"\]\((#[\w-]+)\)", line)
    return []

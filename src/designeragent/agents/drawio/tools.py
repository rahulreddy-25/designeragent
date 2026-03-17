from langchain_core.tools import tool
from pathlib import Path


def _load_skill() -> str:
    skill_path = Path(__file__).parent / "skills" / "SKILL.md"
    return skill_path.read_text()


@tool
def generate_drawio_xml(description: str, diagram_type: str = "flowchart") -> str:
    """
    Generate draw.io XML from a description.

    Args:
        description:  Plain-English description of the diagram
        diagram_type: Type — flowchart, architecture, sequence, erd

    Returns:
        draw.io XML string following skill rules
    """
    skill = _load_skill()
    return (
        f"Generate a {diagram_type} draw.io XML diagram for:\n"
        f"{description}\n\n"
        f"Output ONLY valid draw.io XML starting with <mxGraphModel.\n\n"
        f"--- SKILL ---\n{skill}"
    )


@tool
def save_drawio_to_file(xml_content: str, filename: str = "output_diagram.drawio") -> str:
    """
    Save draw.io XML to a .drawio file.

    Args:
        xml_content: The mxGraphModel XML string
        filename:    Output filename

    Returns:
        Confirmation with saved path
    """
    Path(filename).write_text(xml_content)
    return f"Draw.io diagram saved → {filename}"


@tool
def export_drawio_to_png(drawio_file: str, output_png: str = "") -> str:
    """
    Export a .drawio file to PNG using draw.io CLI.

    Args:
        drawio_file: Path to the .drawio source file
        output_png:  Output PNG path

    Returns:
        Shell command to run
    """
    if not output_png:
        output_png = drawio_file + ".png"
    cmd = f"drawio -x -f png -s 2 -t -o {output_png} {drawio_file}"
    return f"Run to export PNG:\n{cmd}"
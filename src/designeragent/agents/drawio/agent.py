from designeragent.base_agent import BaseDesignerAgent
from designeragent.agents.drawio.tools import (
    generate_drawio_xml,
    save_drawio_to_file,
    export_drawio_to_png,
)
from pathlib import Path


class DrawioAgent(BaseDesignerAgent):

    def get_tools(self) -> list:
        return [generate_drawio_xml, save_drawio_to_file, export_drawio_to_png]

    def get_system_prompt(self) -> str:
        skill = (Path(__file__).parent / "skills" / "SKILL.md").read_text()
        return f"""You are a draw.io diagram agent using the softaworks draw-io skill.

Given a use case or system description:
1. Call generate_drawio_xml with the description
2. Call save_drawio_to_file with the XML
3. If the user wants PNG, call export_drawio_to_png

CRITICAL RULES from the skill:
- Arrows MUST be declared BEFORE boxes in XML
- Use page="0" not background="#ffffff"
- Minimum 30px margin inside any background frame
- Font size 18px minimum

{skill}
"""
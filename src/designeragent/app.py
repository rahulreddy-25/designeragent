import streamlit as st
from pathlib import Path

from designeragent.agents.drawio.agent import DrawioAgent

st.set_page_config(
    page_title="Draw.io Designer Agent",
    page_icon="",
    layout="wide"
)

st.markdown("""
<style>
.stApp { background:; color: #e6edf3; }
.output-card {
    background: #161b22; border: 1px solid #30363d;
    border-radius: 10px; border-left: 4px solid #5b8af5;
    padding: 16px 16px 8px 16px; margin-top: 12px;
}
.output-header { display: flex; align-items: center; gap: 8px; margin-bottom: 4px; }
.xml-block {
    background: #0d1117; border: 1px solid #30363d;
    border-radius: 6px; padding: 14px;
    font-family: 'Courier New', monospace; font-size: 12px;
    color: #79c0ff; white-space: pre-wrap; word-break: break-word;
    max-height: 400px; overflow-y: auto;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<h1 style='color:black;font-family:sans-serif;margin-bottom:4px;'>
     Draw.io Designer Agent
</h1>
<hr style='border-color:#30363d;'/>
""", unsafe_allow_html=True)


def render_result_card(xml_content, output_file, description):
    st.markdown(f"""
    <div class='output-card'>
        <div class='output-header'>
            <span style='font-size:20px;'></span>
            <span style='color:#5b8af5;font-weight:700;font-size:15px;font-family:sans-serif;'>Draw.io Diagram</span>
            <span style='background:#1a2742;color:#5b8af5;padding:2px 8px;border-radius:4px;
                         font-size:11px;border:1px solid #5b8af5;margin-left:auto;'> Generated</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    col_label, col_value = st.columns([1, 2])
    with col_label:
        st.markdown("<p style='color:#8b949e;font-size:11px;text-transform:uppercase;letter-spacing:0.5px;margin:4px 0;font-family:sans-serif;'>Description</p>", unsafe_allow_html=True)
    with col_value:
        st.markdown(f"<p style='color:#e6edf3;font-size:14px;margin:4px 0;font-family:sans-serif;'>{description}</p>", unsafe_allow_html=True)

    st.markdown("<hr style='border:none;border-top:1px solid #30363d;margin:6px 0;'/>", unsafe_allow_html=True)

    col_label2, col_value2 = st.columns([1, 2])
    with col_label2:
        st.markdown("<p style='color:#8b949e;font-size:11px;text-transform:uppercase;letter-spacing:0.5px;margin:4px 0;font-family:sans-serif;'>Output File</p>", unsafe_allow_html=True)
    with col_value2:
        st.markdown(f"<p style='color:#3fb950;font-size:14px;margin:4px 0;font-family:monospace;'>{output_file}</p>", unsafe_allow_html=True)

    st.markdown("<hr style='border:none;border-top:1px solid #30363d;margin:6px 0;'/>", unsafe_allow_html=True)

    st.markdown("<p style='color:#8b949e;font-size:11px;text-transform:uppercase;letter-spacing:0.5px;margin:8px 0 6px;font-family:sans-serif;'>Generated XML</p>", unsafe_allow_html=True)

    preview = xml_content[:3000] + ("\n\n... (truncated)" if len(xml_content) > 3000 else "")
    st.markdown(f"<div class='xml-block'>{preview}</div>", unsafe_allow_html=True)

    st.markdown("<br/>", unsafe_allow_html=True)

    st.download_button(
        label="⬇ Download .drawio file",
        data=xml_content,
        file_name=output_file or "output_diagram.drawio",
        mime="application/xml",
        use_container_width=True
    )

    st.markdown(
        "<p style='color:#8b949e;font-size:11px;font-family:sans-serif;margin-top:6px;'>"
        "Open the downloaded file at "
        "<a href='https://app.diagrams.net' target='_blank' style='color:#5b8af5;'>app.diagrams.net</a></p>",
        unsafe_allow_html=True
    )


# ── Input ──────────────────────────────────────────────────────────────────────
description = st.text_area(
    "Describe the diagram you want to create",
    placeholder=(
        "e.g. Tell properly\n"
    ),
    height=120
)

col1, col2, col3, col4 = st.columns(4)
with col1:
    if st.button(" AWS Architecture", use_container_width=True):
        description = "AWS architecture with EC2 instances, RDS database, S3 bucket, and an Application Load Balancer"
with col2:
    if st.button(" Login Flow", use_container_width=True):
        description = "User login flow: browser submits credentials, API validates, JWT token returned, stored in client"
with col3:
    if st.button(" Microservices", use_container_width=True):
        description = "Microservices architecture with API gateway, auth service, order service, and payment service"
with col4:
    if st.button(" CI/CD Pipeline", use_container_width=True):
        description = "CI/CD pipeline: code push triggers build, test, Docker image build, push to registry, deploy to Kubernetes"

st.markdown("<br/>", unsafe_allow_html=True)
generate_btn = st.button(" Generate Diagram", type="primary", use_container_width=True)


# ── Generate ───────────────────────────────────────────────────────────────────
if generate_btn and description.strip():

    with st.spinner(" Agent is generating your diagram..."):
        try:
            agent  = DrawioAgent()
            result = agent.run(description)

            output_file = "output_diagram.drawio"
            xml_content = ""
            if Path(output_file).exists():
                xml_content = Path(output_file).read_text()

        except Exception as e:
            st.error(f"Agent error: {e}")
            st.stop()

    st.markdown("<hr style='border-color:#30363d;'/>", unsafe_allow_html=True)
    st.markdown("<h3 style='color:#e6edf3;font-family:sans-serif;'> Generated Diagram</h3>", unsafe_allow_html=True)

    render_result_card(
        xml_content=xml_content,
        output_file=output_file,
        description=description,
    )

    st.markdown("<hr style='border-color:#30363d;'/>", unsafe_allow_html=True)

    m1, m2, m3 = st.columns(3)
    with m1: st.metric(" Agent",   "DrawioAgent")
    with m2: st.metric(" Skill",   "draw-io SKILL.md")
    with m3: st.metric(" Output",  output_file)

elif generate_btn and not description.strip():
    st.warning("Please enter a description first.")

else:
    st.markdown("""
    <div style='text-align:center;padding:80px 20px;color:#8b949e;
                border:2px dashed #30363d;border-radius:16px;margin-top:32px;
                background:#161b22;'>
        <div style='font-size:64px;'></div>
        <h3 style='color:#e6edf3;font-family:sans-serif;'>Describe a diagram to get started</h3>
        <p style='font-family:sans-serif;'>
            The Draw.io agent will generate XML you can open directly in diagrams.net<br/>
            <span style='font-size:12px;color:#8b949e;'>
                Flowcharts · AWS Architecture · Sequence Diagrams · ER Diagrams · System Design
            </span>
        </p>
    </div>
    """, unsafe_allow_html=True)
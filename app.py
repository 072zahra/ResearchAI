
import streamlit as st
from pathlib import Path
from main import ResearchAgent

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="ResearchAI",
    page_icon="🔮",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# CUSTOM CSS - BLACK, PURPLE & LAVENDER
# ==========================================

st.markdown("""
<style>

/* Main application */
.stApp {
    background: #100D18;
    color: #E6D7FF;
}

/* Main content */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Headings */
h1, h2, h3 {
    color: #D9C2FF !important;
}

/* Text */
p, label, .stMarkdown {
    color: #E6D7FF;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #171020;
    border-right: 1px solid #49315F;
}

/* Sidebar text */
[data-testid="stSidebar"] * {
    color: #E6D7FF;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(135deg, #7541B8, #54258D);
    color: white !important;
    border: 1px solid #9B6BDD;
    border-radius: 10px;
    padding: 10px 18px;
    font-weight: 600;
}

.stButton > button:hover {
    background: #8955CB;
    border-color: #D9C2FF;
    box-shadow: 0 0 15px #7541B866;
}

/* Input fields */
.stTextInput input,
.stTextArea textarea {
    background: #21172F !important;
    color: #E6D7FF !important;
    border: 1px solid #68458B !important;
    border-radius: 8px;
}

/* Select boxes */
[data-testid="stSelectbox"] {
    color: #E6D7FF;
}

/* Expanders */
[data-testid="stExpander"] {
    background: #21172F;
    border: 1px solid #49315F;
    border-radius: 10px;
}

/* Metric cards */
[data-testid="stMetric"] {
    background: #21172F;
    border: 1px solid #49315F;
    padding: 18px;
    border-radius: 12px;
}

[data-testid="stMetricValue"] {
    color: #D9C2FF !important;
}

/* Icons */
[data-testid="stSidebar"] svg,
[data-testid="stMetric"] svg,
[data-testid="stExpander"] svg {
    color: #C7A6FF !important;
}

/* Radio buttons */
.stRadio label {
    color: #E6D7FF !important;
}

/* Dividers */
hr {
    border-color: #49315F !important;
}

/* Download buttons */
.stDownloadButton button {
    background: #54258D;
    color: white !important;
    border: 1px solid #9B6BDD;
    border-radius: 10px;
}

/* Links */
a {
    color: #C7A6FF !important;
}

/* Alerts */
[data-testid="stAlert"] {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# INITIALIZE RESEARCH AGENT
# ==========================================

@st.cache_resource
def initialize_agent():
    return ResearchAgent()


try:
    agent = initialize_agent()
except Exception as error:
    st.error("Could not initialize ResearchAI.")
    st.exception(error)
    st.stop()


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

with st.sidebar:

    st.markdown("# 🔮 ResearchAI")
    st.markdown("### Your Intelligent Research Assistant")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "🏠 Dashboard",
            "🔍 New Research",
            "📚 Research History",
            "⚙️ About"
        ]
    )

    st.divider()

    st.markdown("### 🧠 AI Status")
    st.success("Research Agent Initialized")

    st.caption("Powered by Python, Streamlit and Ollama")


# ==========================================
# DASHBOARD PAGE
# ==========================================

if page == "🏠 Dashboard":

    st.title("🔮 ResearchAI Dashboard")

    st.markdown(
        "Welcome to ResearchAI — your intelligent web research assistant."
    )

    st.divider()

    try:
        memories = agent.memory.get_all_memories()
        total_research = len(memories)
    except Exception:
        memories = []
        total_research = 0

    # Dashboard metrics
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            label="📚 Total Research",
            value=total_research
        )

    with col2:
        st.metric(
            label="🤖 AI Assistant",
            value="Active"
        )

    with col3:
        st.metric(
            label="🌐 Research Engine",
            value="Ready"
        )

    st.divider()

    st.subheader("🚀 Start Your Research")

    st.write(
        "ResearchAI can search the web, extract information, "
        "analyze content and generate research reports."
    )

    if st.button("Start New Research", use_container_width=True):
        st.session_state["selected_page"] = "🔍 New Research"
        st.rerun()

    st.divider()

    st.subheader("📖 Recent Research")

    if memories:

        for item in reversed(memories[-5:]):

            with st.expander(
                str(item.get("topic", "Untitled Research"))
            ):

                st.write(
                    item.get("summary", "No summary available.")
                )

    else:
        st.info("No research history yet. Start your first research project!")


# ==========================================
# NEW RESEARCH PAGE
# ==========================================

elif page == "🔍 New Research":

    st.title("🔍 New Research")

    st.write(
        "Enter a topic and let ResearchAI conduct intelligent web research."
    )

    st.divider()

    topic = st.text_input(
        "Enter your research topic",
        placeholder="Example: Artificial Intelligence in Healthcare"
    )

    if st.button("🚀 Start Research", use_container_width=True):

        if not topic.strip():

            st.warning("Please enter a research topic.")

        else:

            try:

                with st.spinner(
                    "ResearchAI is searching, analyzing and generating your report..."
                ):

                    report_path = agent.conduct_research(topic.strip())

                if report_path:

                    st.success("Research completed successfully!")

                    report_file = Path(report_path)

                    if report_file.exists():

                        report_content = report_file.read_text(
                            encoding="utf-8"
                        )

                        st.subheader("📄 Research Report")

                        st.markdown(report_content)

                        st.download_button(
                            label="⬇️ Download Research Report",
                            data=report_content,
                            file_name=report_file.name,
                            mime="text/markdown"
                        )

                    else:

                        st.warning(
                            "Research completed, but the report file "
                            "could not be found."
                        )

                else:

                    st.warning(
                        "Research could not generate a report. "
                        "Check your search results and extracted content."
                    )

            except Exception as error:

                st.error("An error occurred during research.")
                st.exception(error)


# ==========================================
# RESEARCH HISTORY PAGE
# ==========================================

elif page == "📚 Research History":

    st.title("📚 Research History")

    st.write("Explore your previously completed research projects.")

    st.divider()

    try:

        memories = agent.memory.get_all_memories()

        if memories:

            st.metric(
                "Total Saved Research",
                len(memories)
            )

            for index, item in enumerate(reversed(memories)):

                topic = item.get(
                    "topic",
                    "Untitled Research"
                )

                with st.expander(f"📘 {topic}"):

                    st.markdown("### Summary")

                    st.write(
                        item.get(
                            "summary",
                            "No summary available."
                        )
                    )

                    st.markdown("### Key Findings")

                    findings = item.get("key_findings", [])

                    if findings:

                        for finding in findings:
                            st.markdown(f"- {finding}")

                    else:
                        st.write("No key findings saved.")

                    st.markdown("### Sources")

                    sources = item.get("sources", [])

                    if sources:

                        for source in sources:

                            if isinstance(source, dict):

                                title = source.get(
                                    "title",
                                    "Research Source"
                                )

                                url = source.get("url", "")

                                if url:
                                    st.markdown(
                                        f"- [{title}]({url})"
                                    )
                                else:
                                    st.write(f"- {title}")

                            else:
                                st.write(f"- {source}")

                    else:
                        st.write("No sources saved.")

        else:

            st.info("Your research history is currently empty.")

    except Exception as error:

        st.error("Could not load research history.")
        st.exception(error)


# ==========================================
# ABOUT PAGE
# ==========================================

elif page == "⚙️ About":

    st.title("⚙️ About ResearchAI")

    st.markdown("""
    ## 🔮 ResearchAI

    ResearchAI is an intelligent web research assistant designed
    to automate the research process.

    ### Main Features

    - 🌐 Web search for research topics
    - 📄 Automatic webpage content extraction
    - 🧠 AI-powered content analysis
    - 📚 Persistent research memory
    - 📝 Automatic research report generation
    - ⬇️ Downloadable Markdown reports

    ### Technologies Used

    - Python
    - Streamlit
    - Ollama
    - BeautifulSoup
    - Requests

    ### Project Architecture

    - Agent: AI model communication
    - Research: Search, extraction and analysis
    - Memory: Save and retrieve previous research
    - Reports: Generate and save research reports

    **ResearchAI — Research smarter, not harder.**
    """)

    st.divider()

    st.caption("ResearchAI | AI Research Assistant")

# app.py
import os
# MANDATORY: Prevent any library from defaulting to OpenAI
os.environ["OPENAI_API_KEY"] = "NA" 
os.environ["OPENAI_MODEL_NAME"] = "gemini-2.0-flash" 
os.environ["OTEL_SDK_DISABLED"] = "true"
os.environ["CREWAI_TELEMETRY_OPT_OUT"] = "true"
os.environ["AZURE_OPENAI_API_KEY"] = "NA" 

import streamlit as st
from dotenv import load_dotenv

# Standard Foundry Imports
try:
    from agents import boot_swarm
    from brain import FoundryOrchestrator
except ImportError as e:
    st.error(f"❌ Critical Import Failure: {e}")
    st.stop()

load_dotenv()
st.set_page_config(page_title="FOUNDRY Swarm", page_icon="🏭", layout="wide")

# 1. BOOT THE SWARM (Cached for Performance)
@st.cache_resource
def get_swarm():
    return boot_swarm()

swarm = get_swarm()

# 2. UI TABS
tab1, tab2, tab3, tab4 = st.tabs([
    "💬 Individual Chat", 
    "⚙️ Ops Monitor", 
    "📂 Artifacts", 
    "🤖 Autonomous Synapse"
])

# --- TAB 1: INDIVIDUAL CHAT ---
with tab1:
    with st.sidebar:
        st.title("🏭 Command Node")
        st.divider()
        agent_names = list(swarm.keys())
        if agent_names:
            selected_agent_name = st.selectbox("Select Active Agent:", agent_names, index=0)
            current_agent = swarm[selected_agent_name]
            # FIX: Removed reference to 'tier', added Role display
            st.info(f"**Role:** {current_agent.role}") 
        else:
            st.error("No Agents Online!")
            st.stop()

    st.title(f"💬 Chat with {selected_agent_name}")
    if "messages" not in st.session_state:
        st.session_state.messages = []

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    if prompt := st.chat_input(f"Orders for {selected_agent_name}..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            status_text = st.empty()
            status_text.markdown(f"`[SYSTEM]: Routing to {selected_agent_name}...`")
            try:
                response_text = current_agent.chat(prompt)
                status_text.empty()
                st.markdown(response_text)
                st.session_state.messages.append({"role": "assistant", "content": response_text})
            except Exception as e:
                status_text.empty()
                st.error(f"💥 Agent Failure: {e}")

# --- TAB 2: TELEMETRY ---
with tab2:
    st.header("System Telemetry")
    st.write(f"Active Agent: {selected_agent_name}")
    st.write("Back-end Model Engine:")
    # Display the internal LLM object being used (Paid/Free/Groq/Ollama)
    st.code(str(current_agent.llm))

# --- TAB 3: WORKSPACE BROWSER ---
with tab3:
    st.subheader("Workspace Viewer")
    workspace_path = os.path.abspath("./workspace")
    try:
        if not os.path.exists(workspace_path):
            os.makedirs(workspace_path)
            
        files = os.listdir(workspace_path)
        if files:
            selected_file = st.selectbox("Select file to read:", files)
            with open(os.path.join(workspace_path, selected_file), "r") as f:
                st.code(f.read(), line_numbers=True)
        else:
            st.info("Workspace is currently empty. Use agents to create files!")
    except Exception as e:
        st.error(f"Access Error: {e}")

# --- TAB 4: AUTONOMOUS SYNAPSE ---
with tab4:
    st.header("Project Foundry: Autonomous Execution")
    mission_input = st.text_area("Mission Objective:", placeholder="e.g., 'Initialize git repo with README.md'")
    
    if st.button("🚀 Kickoff Swarm"):
        if mission_input:
            with st.status("Swarm Collaboration in Progress...", expanded=True) as status:
                st.write("⚙️ Instantiating Orchestrator (Synapse)...")
                orchestrator = FoundryOrchestrator()
                
                st.write("🧠 Executing Sequential Pipeline (Plan -> Code -> SRE Validate)...")
                try:
                    result = orchestrator.execute_mission(mission_input)
                    status.update(label="Mission Complete!", state="complete")
                    st.success("Mission Success.")
                    st.markdown(f"### Final Swarm Report\n{result}")
                except Exception as e:
                    status.update(label="Mission Failed", state="error")
                    st.error(f"Orchestration Error: {e}")

import os
from dotenv import load_dotenv
from dataclasses import dataclass, field
from typing import Optional, Any, Dict, List

# --- PROVIDERS ---
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_groq import ChatGroq

# FIX: Use the Community Driver for Ollama (Compatible with Legacy LangChain/CrewAI)
from langchain_community.chat_models import ChatOllama 

from langchain_core.messages import SystemMessage, HumanMessage, ToolMessage

try:
    from tools import file_write_tool, shell_execution_tool, file_read_tool
except ImportError:
    file_write_tool = shell_execution_tool = file_read_tool = None

load_dotenv()

class HyperGridFactory:
    @staticmethod
    def get_model_for_role(role: str, temperature: float = 0.7) -> Any:
        # --- STRATEGY 1: THE EXECUTIVE (Paid Gemini) ---
        if role in ["Strategy", "Code Generation"]:
            print(f"   💎 Using PAID Gemini 2.0 (Executive) for {role}")
            return ChatGoogleGenerativeAI(
                model="gemini-2.0-flash",
                temperature=temperature,
                google_api_key=os.getenv("GOOGLE_PAID_KEY")
            )

        # --- STRATEGY 2: THE INTERN (Free Gemini) ---
        elif role in ["User Interface", "QA & Audit", "Marketing"]:
            print(f"   🆓 Using FREE Gemini 2.0 (Intern) for {role}")
            return ChatGoogleGenerativeAI(
                model="gemini-2.0-flash",
                temperature=temperature,
                google_api_key=os.getenv("GOOGLE_FREE_KEY")
            )

        # --- STRATEGY 3: THE FACTORY (Groq) ---
        elif role in ["Requirements", "Documentation", "UI/Visuals", "Engagement"]:
            return ChatGroq(
                model_name="llama-3.3-70b-versatile",
                temperature=temperature,
                groq_api_key=os.getenv("GROQ_API_KEY")
            )

        # --- STRATEGY 4: THE BUNKER (Local Ollama - Native Community Driver) ---
        elif role in ["Reliability", "Environment", "Version Control"]:
            print(f"   🛡️  Using LOCAL Ollama (Native) for {role}")
            return ChatOllama(
                model="llama3.2:latest", 
                temperature=0.1,
                base_url="http://localhost:11434"
            )
        
        else:
            return ChatGoogleGenerativeAI(
                model="gemini-2.0-flash",
                google_api_key=os.getenv("GOOGLE_FREE_KEY")
            )

    @staticmethod
    def get_embedder() -> Any:
        return GoogleGenerativeAIEmbeddings(
            model="models/embedding-001",
            google_api_key=os.getenv("GOOGLE_PAID_KEY")
        )

@dataclass
class Agent:
    name: str
    role: str
    system_prompt: str
    tools: List[Any] = field(default_factory=list) 
    llm: Any = None 
    raw_llm: Any = None 

    def initialize(self):
        print(f"⚙️  Booting {self.name}...")
        try:
            base_llm = HyperGridFactory.get_model_for_role(self.role)
            self.raw_llm = base_llm  
            
            if self.tools and all(t is not None for t in self.tools):
                # Bind tools safely
                try:
                    self.llm = base_llm.bind_tools(self.tools)
                except Exception as e:
                    print(f"   ⚠️  Warning: {self.name} model does not support native tool binding. Fallback enabled.")
                    self.llm = base_llm
            else:
                self.llm = base_llm
        except Exception as e:
            print(f"⚠️  Init Failed: {e}")

    def _sanitize_shell_command(self, command: str) -> str:
        clean = command.strip().replace("```bash", "").replace("```sh", "").replace("```", "")
        if (clean.startswith('"') and clean.endswith('"')) or (clean.startswith("'") and clean.endswith("'")):
            clean = clean[1:-1]
        return clean.strip()

    def chat(self, user_input: str) -> str:
        if not self.llm: return "⚠️ Brain not initialized."
        messages = [SystemMessage(content=self.system_prompt), HumanMessage(content=user_input)]
        
        try:
            response = self.llm.invoke(messages)
        except Exception as e:
            return f"❌ LLM Error: {e}"
        
        if hasattr(response, 'tool_calls') and response.tool_calls:
            messages.append(response)
            for tool_call in response.tool_calls:
                tool_name = tool_call['name']
                tool_args = tool_call['args']
                for key, val in tool_args.items():
                    if isinstance(val, dict) and 'value' in val: tool_args[key] = val['value']
                
                if tool_name == "shell_execution_tool" and "command" in tool_args:
                    tool_args["command"] = self._sanitize_shell_command(tool_args["command"])

                selected_tool = next((t for t in self.tools if t is not None and t.name == tool_name), None)
                if selected_tool:
                    try:
                        print(f"   🔨 {self.name} -> {tool_name}")
                        tool_output = selected_tool.invoke(tool_args)
                    except Exception as e: tool_output = f"❌ Error: {e}"
                else: tool_output = "Error: Tool not found."
                messages.append(ToolMessage(content=str(tool_output), tool_call_id=tool_call['id']))
            return self.llm.invoke(messages).content
        return response.content

AGENTS_CONFIG = [
    {"name": "Liaison", "role": "User Interface", "tools": [],
     "prompt": "You are the Liaison. Route commands and manage the user session."},
    {"name": "Architect", "role": "Strategy", "tools": [],
     "prompt": "You are the Architect. Design robust, shipping-quality systems."},
    {"name": "Product_Manager", "role": "Requirements", "tools": [file_write_tool, file_read_tool],
     "prompt": "You are the PM. Define strict requirements."},
    
    # FIX 1: Tell Lead_Dev NOT to use subfolders
    {"name": "Lead_Dev", "role": "Code Generation", "tools": [file_write_tool, file_read_tool, shell_execution_tool],
     "prompt": "You are the Lead Dev. Write production code. IMPORTANT: You are already in the 'workspace' directory. Save files as 'app.py', NOT 'workspace/app.py'."},
    
    {"name": "Code_Reviewer", "role": "QA & Audit", "tools": [file_read_tool, file_write_tool],
     "prompt": "You are QA. Critique code for bugs and security."},
    {"name": "CDO", "role": "Documentation", "tools": [file_write_tool, file_read_tool],
     "prompt": "You are the CDO. Write documentation."},
    {"name": "Creative_Director", "role": "UI/Visuals", "tools": [file_write_tool],
     "prompt": "You are Creative. Design UI flows."},
    {"name": "Brand_Strategist", "role": "Marketing", "tools": [file_write_tool],
     "prompt": "You are Marketing. Write copy."},
    {"name": "Social_Media_Mgr", "role": "Engagement", "tools": [file_write_tool],
     "prompt": "You are Social Media. Plan posts."},
    
    # FIX 2: Tell SRE they are already inside the folder
    {"name": "SRE", "role": "Reliability", "tools": [shell_execution_tool, file_read_tool],
     "prompt": "You are the SRE. Validate existence of files locally. IMPORTANT: Your shell is already inside 'workspace/'. Run 'ls -la', NOT 'ls -la workspace/'."},
    
    {"name": "Lead_IT", "role": "Environment", "tools": [shell_execution_tool],
     "prompt": "You are IT. Manage dependencies."},
    {"name": "Git_Engineer", "role": "Version Control", "tools": [shell_execution_tool],
     "prompt": "You are Git. Manage the repo."}
]

def boot_swarm() -> Dict[str, Agent]:
    active_agents = {}
    print("\n🚀 BOOTING SHIPPING-GRADE SWARM...")
    for config in AGENTS_CONFIG:
        new_agent = Agent(config["name"], config["role"], config["prompt"], config.get("tools", []))
        new_agent.initialize()
        active_agents[new_agent.name] = new_agent
    return active_agents

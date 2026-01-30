import os
# FIX: Force-disable all OpenAI and Telemetry fallbacks immediately
os.environ["OPENAI_API_KEY"] = "NA" 
os.environ["OTEL_SDK_DISABLED"] = "true"
os.environ["CREWAI_TELEMETRY_OPT_OUT"] = "true"

from crewai import Agent as CrewAgent, Crew, Process
from agents import boot_swarm, HyperGridFactory
from tasks import TaskTemplates

class FoundryOrchestrator:
    def __init__(self):
        self.swarm = boot_swarm() 
        self.crew_agents = {}
        self._wrap_agents()

    def _wrap_agents(self):
        for name, agent in self.swarm.items():
            valid_tools = [t for t in agent.tools if t is not None]
            
            # Safe Access
            llm_to_use = getattr(agent, 'raw_llm', agent.llm)

            if not llm_to_use:
                continue

            # INDENTATION FIX: The block below is now correctly aligned
            self.crew_agents[name] = CrewAgent(
                role=agent.role,
                goal=f"Complete {agent.role} objectives.",
                backstory=agent.system_prompt,
                llm=llm_to_use,
                # function_calling_llm removed to prevent Pydantic errors
                tools=valid_tools,
                verbose=True,
                allow_delegation=True if "Strategy" in agent.role else False,
                memory=False 
            )

    def execute_mission(self, user_goal: str):
        planner = self.crew_agents.get("Liaison")
        executor = self.crew_agents.get("Lead_Dev")
        validator = self.crew_agents.get("SRE")

        if not all([planner, executor, validator]):
            return "❌ Error: Required agents failed to initialize."

        tasks = [
            TaskTemplates.design_task(planner, user_goal),
            TaskTemplates.coding_task(executor, "the technical design provided"),
            TaskTemplates.validation_task(validator, "workspace files")
        ]

        # Safe access for Manager LLM
        manager = self.swarm.get("Liaison")
        manager_llm = getattr(manager, 'raw_llm', manager.llm) if manager else None

        foundry_crew = Crew(
            agents=[planner, executor, validator],
            tasks=tasks,
            process=Process.sequential,
            manager_llm=manager_llm, 
            verbose=True,
            memory=False, 
            # FIX: STRICT SCHEMA MATCHING FOR GEMINI EMBEDDINGS
            embedder={
                "provider": "google-generativeai",
                "config": {
                    "model": "models/embedding-001",
                    "api_key": os.getenv("GOOGLE_PAID_KEY"), 
                    "task_type": "retrieval_document"
                }
            }
        )
        return foundry_crew.kickoff()

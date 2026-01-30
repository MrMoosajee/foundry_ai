from crewai import Task

class TaskTemplates:
    @staticmethod
    def design_task(agent, goal):
        return Task(
            description=f"Design the technical architecture for: {goal}. Focus on system flow.",
            expected_output="A technical design document outlining logic and dependencies.",
            agent=agent
        )

    @staticmethod
    def coding_task(agent, architecture):
        return Task(
            description=f"Write the Python code based on this design: {architecture}. Save the output to 'workspace/'.",
            expected_output="Functional Python code residing in the workspace directory.",
            agent=agent
        )

    @staticmethod
    def validation_task(agent, file_name):
        return Task(
            description=f"Verify that {file_name} exists in 'workspace/' and follows SRE safety standards.",
            expected_output="A validation report confirming the file is safe and deployed.",
            agent=agent
        )

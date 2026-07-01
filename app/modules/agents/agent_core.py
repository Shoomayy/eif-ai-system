class AgentCore:

    def __init__(self):
        self.agents = {
            "planner": self.planner_agent,
            "builder": self.builder_agent,
            "analyst": self.analyst_agent
        }

    # -------------------------
    # PLANNER AGENT
    # -------------------------
    def planner_agent(self, task: str):
        return {
            "role": "planner",
            "output": [
                "Break goal into steps",
                "Assign execution order",
                "Define success criteria"
            ]
        }

    # -------------------------
    # BUILDER AGENT
    # -------------------------
    def builder_agent(self, task: str):
        return {
            "role": "builder",
            "output": [
                "Create system structure",
                "Implement core logic",
                "Assemble components"
            ]
        }

    # -------------------------
    # ANALYST AGENT
    # -------------------------
    def analyst_agent(self, task: str):
        return {
            "role": "analyst",
            "output": [
                "Analyze feasibility",
                "Evaluate risks",
                "Optimize plan"
            ]
        }

    # -------------------------
    # ORCHESTRATION BETWEEN AGENTS
    # -------------------------
    def run(self, task: str):

        planner = self.planner_agent(task)
        analyst = self.analyst_agent(task)
        builder = self.builder_agent(task)

        return {
            "input": task,
            "agents": {
                "planner": planner,
                "analyst": analyst,
                "builder": builder
            },
            "final_decision": "Combine planner + analyst + builder outputs"
        }
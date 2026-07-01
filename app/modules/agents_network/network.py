from app.modules.organization_ai.company_brain import CompanyBrain
from app.modules.enterprise.enterprise_memory import EnterpriseMemory


class AgentNetwork:

    def __init__(self):

        self.company = CompanyBrain()
        self.memory = EnterpriseMemory()

        self.agents = {
            "planner": self.planner_agent,
            "analyst": self.analyst_agent,
            "builder": self.builder_agent
        }

    def planner_agent(self, task: str):
        return {"agent": "planner", "score": 0.7, "output": "plan structure"}

    def analyst_agent(self, task: str):
        return {"agent": "analyst", "score": 0.9, "output": "risk analysis"}

    def builder_agent(self, task: str):
        return {"agent": "builder", "score": 0.8, "output": "execution plan"}

    def run(self, task: str):

        results = []

        for name, agent in self.agents.items():

            result = agent(task)
            results.append(result)

            # 🧠 persist agent state
            self.memory.update_agent(name, result)

        # company learns from results
        self.company.observe(results)
        decision = self.company.decide_structure()

        best = max(results, key=lambda x: x["score"])

        self.memory.add_task({
            "task": task,
            "best_agent": best["agent"]
        })

        return {
            "input": task,
            "agents": results,
            "best_agent": best,
            "organization": decision
        }
from app.modules.router.router import Router
from app.modules.memory.memory_store import MemoryStore
from app.modules.agent.agent import Agent

from app.modules.bus.message_bus import MessageBus
from app.modules.nodes.agent_node import AgentNode
from app.modules.events.event_system import EventSystem


class OrchestratorV3:

    def __init__(self):

        self.router = Router()
        self.memory = MemoryStore()
        self.agent = Agent()

        # 🧠 COMPANY INFRASTRUCTURE
        self.bus = MessageBus()
        self.events = EventSystem()

        self.nodes = {
            "planner": AgentNode("planner", self.bus),
            "builder": AgentNode("builder", self.bus),
            "analyst": AgentNode("analyst", self.bus)
        }

    def process(self, text: str):

        # STEP 1: AI THINKING
        agent_output = self.agent.run(text)

        # STEP 2: ROUTING
        result = self.router.route(text)

        # STEP 3: MEMORY SYSTEM
        self.memory.add(text, result)

        # STEP 4: EVENT SYSTEM (NEW COMPANY BEHAVIOR)
        self.events.emit("request_received", {"input": text})

        # STEP 5: DISTRIBUTE TASKS TO NODES
        for node_name in self.nodes:
            self.bus.send(node_name, text)

        node_results = {}

        for name, node in self.nodes.items():
            node_results[name] = node.run()

        # STEP 6: EVENT — NODES FINISHED
        self.events.emit("nodes_completed", node_results)

        # STEP 7: FINAL SYSTEM RESPONSE
        return {
            "input": text,
            "agent": agent_output,
            "result": result,
            "distributed_nodes": node_results,
            "memory": self.memory.get_all(),
            "events": self.events.get_events(),
            "system": "AI COMPANY OS v16 ACTIVE"
        }
from app.modules.router.intent_engine import IntentEngine
from app.modules.router.decision_engine import DecisionEngine
from app.modules.learning.learning_store import LearningStore

from app.modules.engines.execution import ExecutionEngine
from app.modules.engines.organization import OrganizationEngine
from app.modules.engines.general import GeneralEngine


class Router:

    def __init__(self):
        self.intent_engine = IntentEngine()
        self.decision_engine = DecisionEngine()
        self.learning = LearningStore()

    def route(self, text: str):

        # STEP 1: INTENT ANALYSIS
        intent, scores = self.intent_engine.analyze(text)

        # STEP 2: DECISION
        decision = self.decision_engine.decide(intent, scores)

        # STEP 3: LEARNING WEIGHTS
        stats = self.learning.get()

        execution_result = ExecutionEngine().run(text)
        organization_result = OrganizationEngine().run(text)
        general_result = GeneralEngine().run(text)

        results = {
            "execution": execution_result,
            "organization": organization_result,
            "general": general_result
        }

        # STEP 4: SELF-IMPROVING SCORING
        weighted = {
            "execution": decision["confidence"] + stats.get("execution", 0),
            "organization": scores.get("organization", 0) + stats.get("organization", 0),
            "general": stats.get("general", 0)
        }

        best_key = max(weighted, key=weighted.get)
        best_result = results[best_key]

        # STEP 5: LEARNING UPDATE
        self.learning.record(best_key, True)

        return {
            "brain": decision,
            "learning": stats,
            "all_thoughts": results,
            "final_output": best_result
        }
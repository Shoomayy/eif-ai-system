from app.core.cognitive.intent_parser import IntentParser
from app.core.cognitive.reasoning_layer import ReasoningLayer
from app.core.cognitive.memory_core import MemoryCore


class CognitiveEngine:
    """
    Central brain of EIF.
    ORCHESTRATOR that controls reasoning flow.
    """

    def __init__(self):
        self.intent_parser = IntentParser()
        self.reasoning = ReasoningLayer()
        self.memory = MemoryCore()

    def process(self, text: str):

        if not text:
            return {"error": "empty_input"}

        # =========================
        # 1. INTENT LAYER
        # =========================
        parsed = self.intent_parser.parse(text)

        session_id = "default"

        # =========================
        # 2. MEMORY WRITE (store input)
        # =========================
        self.memory.save(session_id, {
            "input": text,
            "intent": parsed.intent,
            "complexity": getattr(parsed, "complexity", None)
        })

        # =========================
        # 3. MEMORY READ (context)
        # =========================
        memory = self.memory.get(session_id)

        # =========================
        # 4. REASONING LAYER
        # =========================
        reasoning = self.reasoning.evaluate(parsed)

        # =========================
        # 5. RISK LAYER
        # =========================
        risk = self.reasoning.risk_assess(parsed, memory)

        # =========================
        # 6. STRATEGY LAYER
        # =========================
        strategy = self.reasoning.strategy_decide(parsed, risk)

        # =========================
        # 7. FINAL OUTPUT
        # =========================
        return {
            "intent": getattr(parsed, "intent", None),
            "complexity": getattr(parsed, "complexity", None),
            "required_layers": getattr(parsed, "required_layers", None),

            "reasoning": reasoning,
            "memory": memory,
            "risk": risk,
            "strategy": strategy,

            "final_decision": self._extract_decision(strategy),
            "status": "cognitive_pipeline_v3"
        }

    # =========================
    # DECISION NORMALIZER
    # =========================
    def _extract_decision(self, strategy):
        if isinstance(strategy, dict):
            return strategy.get("decision") or strategy
        return strategy
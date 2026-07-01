from dataclasses import dataclass
from typing import List


@dataclass
class ParsedIntent:
    intent: str
    complexity: str
    required_layers: List[str]


class IntentParser:
    """
    Extracts structured intent from raw user request.
    First step of cognition.
    """

    def parse(self, text: str) -> ParsedIntent:
        text_lower = text.lower()

        # intent detection
        if "build" in text_lower or "create" in text_lower:
            intent = "build_product"
        elif "analyze" in text_lower or "risk" in text_lower:
            intent = "analysis"
        elif "plan" in text_lower:
            intent = "planning"
        else:
            intent = "general"

        # complexity detection
        word_count = len(text.split())

        if word_count > 12:
            complexity = "high"
        elif word_count > 6:
            complexity = "medium"
        else:
            complexity = "low"

        # required layers
        required_layers = ["memory", "decision"]

        if intent == "build_product":
            required_layers += ["strategy", "planning", "execution"]

        if intent == "analysis":
            required_layers += ["risk", "decision"]

        return ParsedIntent(
            intent=intent,
            complexity=complexity,
            required_layers=required_layers
        )
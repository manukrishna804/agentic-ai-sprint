import re


class ModelRouter:

    def __init__(self):

        self.fast_model = "openai/gpt-oss-20b"
        self.powerful_model = "openai/gpt-oss-120b"

        self.routing_stats = {
            "fast_model": 0,
            "powerful_model": 0,
            "total_requests": 0
        }

        self.complexity_keywords = [
            "analyze",
            "architecture",
            "debug",
            "optimize",
            "compare",
            "evaluate",
            "reason",
            "security analysis",
            "system design",
            "step by step",
            "detailed explanation",
            "complex",
            "research",
            "implement",
            "algorithm"
        ]

    def calculate_complexity(self, prompt: str) -> dict:

        text = prompt.lower()

        score = 0
        reasons = []

        # Prompt length
        if len(text) > 1500:
            score += 2
            reasons.append("Long prompt")

        elif len(text) > 700:
            score += 1
            reasons.append("Moderate prompt length")

        # Complexity keywords
        matched_keywords = [
            keyword
            for keyword in self.complexity_keywords
            if keyword in text
        ]

        if len(matched_keywords) >= 3:
            score += 3

        elif len(matched_keywords) >= 1:
            score += 1

        if matched_keywords:
            reasons.append(
                f"Complexity keywords: {', '.join(matched_keywords)}"
            )

        # Code-related content
        if re.search(
            r"```|def\s+\w+|class\s+\w+|import\s+\w+",
            text
        ):

            score += 2
            reasons.append("Code-related request")

        # Multiple questions
        if text.count("?") >= 3:
            score += 1
            reasons.append("Multiple questions")

        if score >= 4:
            complexity = "HIGH"
            selected_model = self.powerful_model

        else:
            complexity = "LOW"
            selected_model = self.fast_model

        return {
            "complexity": complexity,
            "complexity_score": score,
            "selected_model": selected_model,
            "reasons": reasons
        }

    def route(self, prompt: str, manual_model: str = None):

        analysis = self.calculate_complexity(prompt)

        if manual_model:

            if manual_model not in [
                self.fast_model,
                self.powerful_model
            ]:

                raise ValueError(
                    f"Unsupported model: {manual_model}"
                )

            selected_model = manual_model
            routing_type = "MANUAL"

        else:

            selected_model = analysis["selected_model"]
            routing_type = "AUTOMATIC"

        if selected_model == self.fast_model:
            self.routing_stats["fast_model"] += 1

        else:
            self.routing_stats["powerful_model"] += 1

        self.routing_stats["total_requests"] += 1

        return {
            "routing_type": routing_type,
            "selected_model": selected_model,
            "complexity": analysis["complexity"],
            "complexity_score": analysis["complexity_score"],
            "reasons": analysis["reasons"]
        }

    def get_stats(self):

        return self.routing_stats.copy()


model_router = ModelRouter()
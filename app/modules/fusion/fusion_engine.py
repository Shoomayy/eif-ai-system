class FusionEngine:

    def merge(self, results: list):

        if not results:
            return {
                "error": "no results"
            }

        return {
            "merged_engine_output": results,
            "summary": results[0]
        }
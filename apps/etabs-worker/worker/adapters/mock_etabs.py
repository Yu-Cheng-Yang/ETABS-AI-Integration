class MockEtabsAdapter:
    def create_model(self, model_plan: dict) -> dict:
        return {
            "status": "created",
            "mode": "mock",
            "operation_count": len(model_plan.get("operations", [])),
            "model_file": "artifacts/etabs-models/mock_model.edb",
        }

    def run_analysis(self, model_file: str) -> dict:
        return {
            "status": "complete",
            "model_file": model_file,
            "results": {
                "max_story_drift_ratio": 0.0015,
                "base_shear_kn": 1250.0,
            },
        }

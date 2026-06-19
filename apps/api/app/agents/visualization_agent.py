from app.schemas.agent_contracts import ViewerScene


def run_visualization_agent(model: dict) -> dict:
    if "model" in model:
        model = model["model"]

    scene = ViewerScene(
        project_id=model.get("project_id", "unassigned"),
        model_version_id=model.get("model_version_id", "draft"),
        units=model.get("units", "kN-m"),
        nodes=[],
        members=[],
        stories=model.get("stories", []),
        result_color_maps={},
        element_metadata={
            "note": "Convert validated model geometry into Three.js scene data here."
        },
    )
    return scene.model_dump()

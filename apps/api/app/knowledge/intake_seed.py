from app.schemas.knowledge import KnowledgeChunk, KnowledgeDocument


INTAKE_KNOWLEDGE_DOCUMENTS = [
    KnowledgeDocument(
        title="Default Structural Intake Checklist",
        document_type="intake_template",
        source="internal://intake/default-structural-checklist",
        metadata={"building_type": "all", "agent": "intake_agent"},
    ),
    KnowledgeDocument(
        title="ETABS Initial Modeling Rules",
        document_type="etabs_modeling_rule",
        source="internal://etabs/initial-modeling-rules",
        metadata={"agent": "intake_agent"},
    ),
    KnowledgeDocument(
        title="Common Structural Terminology",
        document_type="terminology_dictionary",
        source="internal://terminology/structural",
        metadata={"agent": "intake_agent"},
    ),
]

INTAKE_KNOWLEDGE_CHUNKS = [
    KnowledgeChunk(
        document_id=INTAKE_KNOWLEDGE_DOCUMENTS[0].id,
        chunk_index=0,
        document_type="intake_template",
        priority="office_standard",
        tags=["required-fields", "project-brief"],
        content=(
            "For structural model intake, collect building use, location, units, "
            "story count, story heights, grid spacing, structural system, material "
            "system, gravity loads, lateral load criteria, design code, and analysis intent."
        ),
        metadata={"building_type": "all"},
    ),
    KnowledgeChunk(
        document_id=INTAKE_KNOWLEDGE_DOCUMENTS[0].id,
        chunk_index=1,
        document_type="clarification_question_set",
        priority="office_standard",
        tags=["clarification", "loads"],
        content=(
            "If loads are not provided, ask for dead load, live load, facade load, "
            "mechanical allowance, wind criteria, seismic criteria, and preferred load combinations."
        ),
        metadata={"building_type": "all"},
    ),
    KnowledgeChunk(
        document_id=INTAKE_KNOWLEDGE_DOCUMENTS[1].id,
        chunk_index=0,
        document_type="etabs_modeling_rule",
        priority="office_standard",
        tags=["etabs", "grid", "stories"],
        content=(
            "ETABS model setup should define units before materials, grids, stories, "
            "sections, geometry, restraints, load patterns, load cases, combinations, and analysis settings."
        ),
        metadata={"operation_phase": "setup"},
    ),
    KnowledgeChunk(
        document_id=INTAKE_KNOWLEDGE_DOCUMENTS[1].id,
        chunk_index=1,
        document_type="unit_convention",
        priority="office_standard",
        tags=["units", "defaults"],
        content=(
            "Use kN-m as the default unit system for metric building projects unless "
            "the user specifies N-mm, kip-ft, or another system."
        ),
        metadata={"default_units": "kN-m"},
    ),
    KnowledgeChunk(
        document_id=INTAKE_KNOWLEDGE_DOCUMENTS[2].id,
        chunk_index=0,
        document_type="terminology_dictionary",
        priority="generic",
        tags=["terminology", "structural-system"],
        content=(
            "RC frame, reinforced concrete frame, and concrete moment frame should map "
            "to structural_system='concrete moment frame' unless walls or bracing are specified."
        ),
        metadata={"term": "RC frame"},
    ),
    KnowledgeChunk(
        document_id=INTAKE_KNOWLEDGE_DOCUMENTS[2].id,
        chunk_index=1,
        document_type="example_project",
        priority="example",
        tags=["example", "office"],
        content=(
            "Example office brief: 3-story concrete office building, 30 m by 20 m, "
            "5 m grid, 3.5 m story height. Missing information normally includes "
            "design code, loads, lateral system, site class, and load combinations."
        ),
        metadata={"building_type": "office"},
    ),
]

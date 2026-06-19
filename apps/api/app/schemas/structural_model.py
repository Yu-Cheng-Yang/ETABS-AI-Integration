from typing import Any, Literal

from pydantic import BaseModel, Field


class Story(BaseModel):
    name: str
    elevation_m: float
    height_m: float


class GridSystem(BaseModel):
    x_spacing_m: list[float]
    y_spacing_m: list[float]


class Material(BaseModel):
    name: str
    type: str
    compressive_strength_mpa: float | None = None
    yield_strength_mpa: float | None = None


class FrameSection(BaseModel):
    name: str
    material: str
    section_type: str
    dimensions_mm: dict[str, float]


class LoadPattern(BaseModel):
    name: str
    type: str
    self_weight_multiplier: float = 0.0
    description: str | None = None


class LoadCase(BaseModel):
    name: str
    type: str
    load_patterns: list[str] = Field(default_factory=list)


class LoadCombination(BaseModel):
    name: str
    type: str = "linear_add"
    factors: dict[str, float] = Field(default_factory=dict)


class SlabSystem(BaseModel):
    system_type: str | None = None
    thickness_mm: float | None = None
    material: str | None = None
    assumptions: list[str] = Field(default_factory=list)


class SupportDefinition(BaseModel):
    support_type: str = "fixed"
    location: str = "base"
    restrained_dofs: list[str] = Field(default_factory=lambda: ["UX", "UY", "UZ"])


class DesignCriteria(BaseModel):
    design_code: str | None = None
    drift_limit: str | None = None
    importance_category: str | None = None
    site_class: str | None = None


class StructuralModel(BaseModel):
    units: str = "kN-m"
    structural_system: str = "concrete moment frame"
    stories: list[Story]
    grid: GridSystem
    materials: list[Material]
    frame_sections: list[FrameSection]
    load_patterns: list[LoadPattern] = Field(default_factory=list)
    load_cases: list[LoadCase] = Field(default_factory=list)
    load_combinations: list[LoadCombination] = Field(default_factory=list)
    slab_system: SlabSystem = Field(default_factory=SlabSystem)
    supports: list[SupportDefinition] = Field(default_factory=list)
    design_criteria: DesignCriteria = Field(default_factory=DesignCriteria)
    modeling_scope: list[str] = Field(default_factory=list)
    assumptions: list[str] = Field(default_factory=list)


class DraftStructuralModel(BaseModel):
    draft_id: str
    project_id: str
    brief_id: str | None = None
    model: StructuralModel
    confidence_by_category: dict[str, float] = Field(default_factory=dict)
    ambiguities: list[str] = Field(default_factory=list)
    assumptions: list[str] = Field(default_factory=list)
    missing_information: list[str] = Field(default_factory=list)
    source_prompt: str | None = None
    retrieval_references: list[str] = Field(default_factory=list)


ValidationSeverity = Literal["info", "warning", "error"]
ValidationStatus = Literal[
    "valid",
    "valid_with_warnings",
    "invalid",
    "requires_engineer_approval",
]


class ValidationIssue(BaseModel):
    code: str
    severity: ValidationSeverity
    message: str
    field_path: str | None = None
    blocking: bool = False


class ValidatedStructuralModel(BaseModel):
    validated_model_id: str
    project_id: str
    model_version_id: str
    source_draft_id: str | None = None
    model: StructuralModel
    status: ValidationStatus
    valid: bool
    issues: list[ValidationIssue] = Field(default_factory=list)
    errors: list[ValidationIssue] = Field(default_factory=list)
    warnings: list[ValidationIssue] = Field(default_factory=list)
    assumptions_approved: list[str] = Field(default_factory=list)
    assumptions_requiring_approval: list[str] = Field(default_factory=list)
    validation_summary: str | None = None
    checked_rules: list[str] = Field(default_factory=list)


EtabsOperationName = Literal[
    "initialize_model",
    "set_units",
    "define_grid",
    "define_stories",
    "define_material",
    "define_frame_section",
    "define_shell_section",
    "create_joint",
    "create_frame",
    "create_shell",
    "assign_restraint",
    "define_load_pattern",
    "define_load_case",
    "assign_joint_load",
    "assign_frame_load",
    "assign_shell_load",
    "define_load_combination",
    "set_analysis_options",
    "save_model",
    "run_analysis",
    "extract_results",
]

EtabsOperationPhase = Literal[
    "setup",
    "definitions",
    "geometry",
    "assignments",
    "loads",
    "analysis",
    "results",
    "persistence",
]


class EtabsOperation(BaseModel):
    id: str = Field(description="Stable operation ID, unique within the plan.")
    operation: EtabsOperationName
    phase: EtabsOperationPhase
    parameters: dict[str, Any] = Field(default_factory=dict)
    depends_on: list[str] = Field(default_factory=list)
    creates: list[str] = Field(default_factory=list)
    description: str | None = None
    rollback_hint: str | None = None


class EtabsModelPlan(BaseModel):
    plan_id: str
    project_id: str
    model_version_id: str
    units: str
    target_etabs_version: str | None = None
    source_model_hash: str | None = None
    assumptions: list[str] = Field(default_factory=list)
    warnings: list[str] = Field(default_factory=list)
    operations: list[EtabsOperation]
    required_approvals: list[str] = Field(default_factory=list)

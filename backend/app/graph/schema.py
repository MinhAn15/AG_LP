from pydantic import BaseModel, Field
from typing import List, Optional, Literal
from enum import Enum

# Enums based on Thesis
class SkillLevel(str, Enum):
    REMEMBER = "Remember"
    UNDERSTAND = "Understand"
    APPLY = "Apply"
    ANALYZE = "Analyze"
    EVALUATE = "Evaluate"
    CREATE = "Create"

class Difficulty(str, Enum):
    FOUNDATIONAL = "FOUNDATIONAL"
    STANDARD = "STANDARD"
    ADVANCED = "ADVANCED"

class RelationshipType(str, Enum):
    REQUIRES = "REQUIRES"
    IS_PREREQUISITE_OF = "IS_PREREQUISITE_OF"
    NEXT = "NEXT"
    REMEDIATES = "REMEDIATES"
    HAS_ALTERNATIVE_PATH = "HAS_ALTERNATIVE_PATH"
    SIMILAR_TO = "SIMILAR_TO"
    IS_SUBCONCEPT_OF = "IS_SUBCONCEPT_OF"

# Table 2.3: KnowledgeNode Attributes
class KnowledgeNode(BaseModel):
    node_id: str = Field(..., description="Unique identifier, e.g., concept:sql_select")
    node_label: str = Field("Concept", description="Label of the node")
    sanitized_concept: str = Field(..., description="Normalized concept name")
    context: str = Field(..., description="Learning context")
    definition: str = Field(..., description="Concept definition")
    example: str = Field(..., description="Illustrative example")
    learning_objective: str = Field(..., description="Bloom's taxonomy objective")
    skill_level: SkillLevel
    time_estimate: int = Field(..., description="Estimated learning time in minutes")
    difficulty: Difficulty
    priority: int = Field(..., ge=1, le=5, description="Priority 1-5")
    prerequisites: List[str] = Field(default_factory=list, description="List of prerequisite Node IDs")
    semantic_tags: List[str] = Field(default_factory=list, description="Up to 20 semantic tags")
    focused_semantic_tags: List[str] = Field(default_factory=list, description="5 focused tags")
    
    # Optional attributes
    learning_style_preference: Optional[str] = None
    real_world_application: Optional[str] = None

# Table 2.4: Relationship Attributes
class Relationship(BaseModel):
    source_id: str
    target_id: str
    type: RelationshipType
    weight: int = Field(..., ge=1, le=5, description="Importance weight 1-5")
    dependency: int = Field(..., ge=1, le=5, description="Dependency level 1-5")

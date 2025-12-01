import re
from typing import List, Dict, Any
from app.graph.schema import KnowledgeNode, Relationship, RelationshipType, SkillLevel, Difficulty
from app.graph.neo4j_client import db

class KnowledgeExtractionAgent:
    def __init__(self):
        print("Initialized Knowledge Extraction Agent (Rule-Based Mock)")

    def process_document(self, file_path: str) -> Dict[str, Any]:
        print(f"Processing document: {file_path}")
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Simple parsing logic (simulating LLM extraction)
            blocks = content.split("# Topic: ")
            extracted_count = 0
            
            for block in blocks:
                if not block.strip():
                    continue
                
                lines = block.strip().split('\n')
                topic_name = lines[0].strip()
                
                data = {}
                for line in lines[1:]:
                    if ':' in line:
                        key, value = line.split(':', 1)
                        data[key.strip()] = value.strip()
                
                # Create Node ID
                node_id = f"concept:{topic_name.lower().replace(' ', '_')}"
                
                # Map string to Enum
                skill_level = SkillLevel(data.get("Skill Level", "Remember"))
                difficulty = Difficulty(data.get("Difficulty", "STANDARD"))
                
                # Parse lists
                tags = [t.strip() for t in data.get("Tags", "").split(',')] if data.get("Tags") else []
                prereqs_raw = data.get("Prerequisites", "")
                prereqs = [f"concept:{p.strip().lower().replace(' ', '_')}" for p in prereqs_raw.split(',')] if prereqs_raw else []

                node = KnowledgeNode(
                    node_id=node_id,
                    sanitized_concept=topic_name,
                    context=data.get("Context", "General"),
                    definition=data.get("Definition", "No definition"),
                    example=data.get("Example", "No example"),
                    learning_objective=data.get("Objective", "No objective"),
                    skill_level=skill_level,
                    time_estimate=int(data.get("Time Estimate", 15)),
                    difficulty=difficulty,
                    priority=int(data.get("Priority", 3)),
                    prerequisites=prereqs,
                    semantic_tags=tags,
                    focused_semantic_tags=tags[:5]
                )
                
                # Add to DB
                db.add_node(node)
                extracted_count += 1
                
                # Create Relationships (Prerequisites)
                for prereq_id in prereqs:
                    rel = Relationship(
                        source_id=node_id,
                        target_id=prereq_id,
                        type=RelationshipType.REQUIRES,
                        weight=5,
                        dependency=5
                    )
                    db.add_relationship(rel)
                    
            return {
                "status": "success",
                "extracted_concepts": extracted_count,
                "message": f"Successfully extracted {extracted_count} concepts from {file_path}"
            }
            
        except Exception as e:
            print(f"Error processing document: {e}")
            return {"status": "error", "message": str(e)}

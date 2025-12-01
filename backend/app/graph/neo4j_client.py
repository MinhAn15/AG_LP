from typing import List, Dict, Any, Optional
from app.graph.schema import KnowledgeNode, Relationship, RelationshipType

class MockNeo4jClient:
    def __init__(self):
        self.nodes: Dict[str, KnowledgeNode] = {}
        self.relationships: List[Relationship] = []
        print("Initialized Mock Neo4j Client with Strict Schema")
        self._seed_data()

    def _seed_data(self):
        # Seed with some sample data matching the schema
        sql_basics = KnowledgeNode(
            node_id="concept:sql_basics",
            sanitized_concept="SQL Basics",
            context="database",
            definition="Standard language for relational databases",
            example="SELECT * FROM table",
            learning_objective="Understand what SQL is",
            skill_level="Remember",
            time_estimate=15,
            difficulty="FOUNDATIONAL",
            priority=5,
            semantic_tags=["sql", "database", "query"],
            focused_semantic_tags=["sql", "intro"]
        )
        
        sql_select = KnowledgeNode(
            node_id="concept:sql_select",
            sanitized_concept="SELECT Statement",
            context="database",
            definition="Command to retrieve data",
            example="SELECT name FROM users",
            learning_objective="Retrieve specific columns",
            skill_level="Understand",
            time_estimate=20,
            difficulty="STANDARD",
            priority=4,
            prerequisites=["concept:sql_basics"],
            semantic_tags=["sql", "select", "query"],
            focused_semantic_tags=["select", "retrieval"]
        )

        # Remedial Content
        sql_video = KnowledgeNode(
            node_id="resource:sql_intro_video",
            sanitized_concept="SQL Intro Video",
            context="video",
            definition="Visual explanation of SQL",
            example="Video URL...",
            learning_objective="Visual reinforcement",
            skill_level="Remember",
            time_estimate=10,
            difficulty="FOUNDATIONAL",
            priority=1,
            semantic_tags=["sql", "video", "remedial"],
            focused_semantic_tags=["intro"]
        )
        self.add_node(sql_video)

        self.add_relationship(Relationship(
            source_id="resource:sql_intro_video",
            target_id="concept:sql_basics",
            type=RelationshipType.REMEDIATES,
            weight=10,
            dependency=0
        ))

    def add_node(self, node: KnowledgeNode):
        self.nodes[node.node_id] = node

    def add_relationship(self, rel: Relationship):
        self.relationships.append(rel)

    def get_node(self, node_id: str) -> Optional[KnowledgeNode]:
        return self.nodes.get(node_id)

    def get_outgoing_relationships(self, node_id: str, rel_type: RelationshipType = None) -> List[Relationship]:
        return [
            r for r in self.relationships 
            if r.source_id == node_id and (rel_type is None or r.type == rel_type)
        ]

    def get_remedial_nodes(self, node_id: str) -> List[KnowledgeNode]:
        # Find nodes that REMEDIATE the given node_id
        # Relationship: RemedialNode -[REMEDIATES]-> ProblemNode
        remedial_rels = [
            r for r in self.relationships
            if r.target_id == node_id and r.type == RelationshipType.REMEDIATES
        ]
        return [self.nodes[r.source_id] for r in remedial_rels if r.source_id in self.nodes]

    def get_graph_data(self) -> Dict[str, Any]:
        # Format for Vis.js: { nodes: [], edges: [] }
        vis_nodes = []
        for n in self.nodes.values():
            vis_nodes.append({
                "id": n.node_id,
                "label": n.sanitized_concept,
                "title": f"Level: {n.skill_level}\nTime: {n.time_estimate}m",
                "group": n.difficulty
            })
            
        vis_edges = []
        for r in self.relationships:
            vis_edges.append({
                "from": r.source_id,
                "to": r.target_id,
                "label": r.type,
                "arrows": "to"
            })
            
        return {"nodes": vis_nodes, "edges": vis_edges}

    def query(self, query: str, parameters: Dict[str, Any] = None) -> List[Dict[str, Any]]:
        print(f"Mock Query Executed: {query} | Params: {parameters}")
        # Simple mock query handler for demonstration
        if "MATCH (n:Concept)" in query:
            return [{"n": node.dict()} for node in self.nodes.values()]
        return []

    def close(self):
        print("Mock Client Closed")

# Singleton instance
db = MockNeo4jClient()

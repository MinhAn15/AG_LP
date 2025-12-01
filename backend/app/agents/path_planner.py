from typing import List, Dict, Any
from app.graph.neo4j_client import db, RelationshipType

class PathPlannerAgent:
    def __init__(self):
        print("Initialized Path Planner Agent with Weighted Traversal")

    def generate_path(self, user_profile: Dict[str, Any]) -> List[Dict[str, Any]]:
        # This logic simulates the "Agentic" path planning described in the thesis
        # It traverses the graph starting from the goal's prerequisites
        
        goal = user_profile.get("goals", ["SQL Basics"])[0]
        print(f"Generating path for goal: {goal}")
        
        # 1. Find the goal node (Simulated lookup)
        # In a real scenario, we'd query the DB for the node matching the goal
        target_node_id = "concept:sql_select" # Assuming goal leads here for demo
        
        path = []
        visited = set()
        
        def traverse(node_id):
            if node_id in visited:
                return
            visited.add(node_id)
            
            # Get prerequisites (REQUIRES relationship)
            prereqs = db.get_outgoing_relationships(node_id, RelationshipType.REQUIRES)
            
            # Recursively visit prerequisites first (Bottom-up approach)
            for rel in prereqs:
                traverse(rel.target_id)
            
            # Add current node to path
            node = db.get_node(node_id)
            if node:
                path.append(node.dict())

        traverse(target_node_id)
        
        return path

    def update_path(self, current_path: List[Dict[str, Any]], completed_node_id: str, score: float = 1.0) -> List[Dict[str, Any]]:
        # Simulate dynamic updates: Remove completed node and potentially add next steps
        print(f"Updating path. Completed: {completed_node_id}, Score: {score}")
        
        updated_path = [node for node in current_path if node['id'] != completed_node_id]
        
        # Remediation Logic
        if score < 0.7:
            print(f"Score {score} is below threshold. Finding remedial content for {completed_node_id}...")
            remedial_nodes = db.get_remedial_nodes(completed_node_id)
            if remedial_nodes:
                print(f"Found {len(remedial_nodes)} remedial nodes. Inserting into path.")
                # Insert remedial nodes at the beginning of the path
                for r_node in remedial_nodes:
                    updated_path.insert(0, r_node.dict())
            else:
                print("No remedial content found.")
        
        # Logic to add next steps if the path is getting short (Simulated)
        if len(updated_path) < 2:
            # In a real system, we'd query for the next set of dependencies
            print("Path is short, checking for next steps...")
            # For demo, we just return the remaining path
            
        return updated_path

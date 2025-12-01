from app.agents.knowledge_extraction import KnowledgeExtractionAgent
from app.agents.learner_profiler import LearnerProfilerAgent
from app.agents.path_planner import PathPlannerAgent
from app.agents.tutor import TutorAgent
from app.agents.evaluator import EvaluatorAgent

class AgentWorkflow:
    def __init__(self):
        self.extractor = KnowledgeExtractionAgent()
        self.profiler = LearnerProfilerAgent()
        self.planner = PathPlannerAgent()
        self.tutor = TutorAgent()
        self.evaluator = EvaluatorAgent()
        print("Agent Workflow Initialized with Enhanced Agents")

    def start_learning_session(self, user_id: str, goal: str):
        # 1. Create/Retrieve Profile
        profile = self.profiler.create_profile(user_id, [goal], "Beginner")
        # 2. Generate Path using Graph Traversal
        path = self.planner.generate_path(profile)
        
        return {"profile": profile, "path": path}

    def chat(self, user_id: str, message: str):
        # In a real system, we'd fetch context from DB
        context = {"user_id": user_id, "current_topic": "SQL Basics"}
        return self.tutor.get_response(user_id, message, context)

    def extract_knowledge(self, file_path: str):
        return self.extractor.process_document(file_path)

    def evaluate_quiz(self, user_id: str, topic: str, question: str, answer: str):
        activity_data = {
            "topic": topic,
            "question": question,
            "user_answer": answer
        }
        return self.evaluator.evaluate_progress(user_id, activity_data)

    def update_learning_path(self, user_id: str, completed_node_id: str, score: float):
        # In a real app, we'd fetch the current path from DB
        # Here we simulate by generating a fresh path and filtering
        # For the demo, we'll just return a success message or a modified path
        
        # Simulate fetching current path (mock)
        current_path = self.planner.generate_path({"goals": ["SQL Basics"]})
        
        updated_path = self.planner.update_path(current_path, completed_node_id, score)
        return {"status": "path_updated", "updated_path": updated_path}

    def get_knowledge_graph(self):
        from app.graph.neo4j_client import db
        return db.get_graph_data()

workflow = AgentWorkflow()

from typing import Dict, Any

class EvaluatorAgent:
    def __init__(self):
        print("Initialized Evaluator Agent (Keyword-Based Mock)")

    def evaluate_progress(self, user_id: str, activity_data: Dict[str, Any]) -> Dict[str, Any]:
        print(f"Evaluating progress for {user_id} | Data: {activity_data}")
        
        # In a real system, this would use an LLM to grade the answer against the concept definition
        question = activity_data.get("question", "")
        answer = activity_data.get("user_answer", "").lower()
        topic = activity_data.get("topic", "")
        
        score = 0
        feedback = ""
        next_recommendation = ""
        
        # Simple keyword matching for demo
        keywords = {
            "SQL Basics": ["database", "language", "relational"],
            "SELECT Statement": ["retrieve", "data", "column", "table"],
            "WHERE Clause": ["filter", "condition", "extract"],
            "JOIN Operations": ["combine", "tables", "rows"]
        }
        
        expected_keywords = keywords.get(topic, [])
        matched_keywords = [k for k in expected_keywords if k in answer]
        
        if len(matched_keywords) >= 2:
            score = 100
            feedback = "Excellent! You've grasped the key concepts."
            next_recommendation = "Ready for the next topic."
        elif len(matched_keywords) == 1:
            score = 70
            feedback = "Good start, but try to elaborate more on the details."
            next_recommendation = "Review the examples again."
        else:
            score = 40
            feedback = "It seems you might be missing some core ideas. Let's review."
            next_recommendation = "Recommended: Re-read the definition and try the practice problem."
            
        return {
            "score": score,
            "feedback": feedback,
            "next_recommendation": next_recommendation,
            "matched_keywords": matched_keywords
        }

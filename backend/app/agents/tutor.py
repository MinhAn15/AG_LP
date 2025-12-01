from typing import Dict, Any

class TutorAgent:
    def __init__(self):
        self.system_prompt = """
        You are an AI Tutor based on Harvard Pedagogical Principles.
        1. Active Learning: Don't just give answers. Ask questions to guide the student.
        2. Cognitive Load: Keep explanations simple and focused.
        3. One Step at a Time: Break down complex topics.
        4. Encourage Self-Thinking: Ask "What do you think?"
        5. Growth Mindset: Praise effort, not just intelligence.
        6. Personalized Feedback: Adapt to the user's level.
        7. Hallucination Prevention: If you don't know, admit it.
        """
        self.history = [] # Simple in-memory history for the session

    def get_response(self, user_id: str, message: str, context: Dict[str, Any] = None) -> str:
        # In a real implementation, we would send the history + message to the LLM.
        # Here we simulate context-aware responses.
        
        self.history.append({"role": "user", "content": message})
        
        print(f"Tutor Agent (User: {user_id}): {message}")
        print(f"Context: {context}")
        
        # Simulated Socratic Logic based on keywords
        response = ""
        msg_lower = message.lower()
        
        if "what is" in msg_lower:
            response = f"That's a great question about {message.split('is')[-1].strip()}. Before I explain, what is your current understanding of it?"
        elif "i think" in msg_lower or "because" in msg_lower:
            response = "That's a solid line of reasoning. Can you think of a scenario where this might not apply?"
        elif "help" in msg_lower:
            response = "I'm here to help! Let's break this down. What's the specific part you're finding difficult?"
        else:
            response = "Interesting point. How does that relate to the core concept of SQL?"
            
        self.history.append({"role": "assistant", "content": response})
        return response

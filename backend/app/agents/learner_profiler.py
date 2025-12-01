class LearnerProfilerAgent:
    def __init__(self):
        self.profiles = {}
        print("Learner Profiler Agent Initialized")

    def create_profile(self, user_id: str, goals: list, level: str):
        self.profiles[user_id] = {
            "goals": goals,
            "level": level,
            "history": []
        }
        print(f"Created profile for {user_id}")
        return self.profiles[user_id]

    def get_profile(self, user_id: str):
        return self.profiles.get(user_id)

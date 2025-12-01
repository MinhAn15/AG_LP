from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from app.core.config import settings
from app.graph.neo4j_client import db
from app.agents.workflow import workflow
import os

app = FastAPI(title=settings.PROJECT_NAME)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# API Models
class UserRequest(BaseModel):
    user_id: str
    goal: str

class ChatRequest(BaseModel):
    user_id: str
    message: str

class QuizRequest(BaseModel):
    user_id: str
    topic: str
    question: str
    answer: str

class UpdatePathRequest(BaseModel):
    user_id: str
    completed_node_id: str
    score: float

# API Routes
@app.post("/api/start")
def start_session(req: UserRequest):
    return workflow.start_learning_session(req.user_id, req.goal)

@app.post("/api/chat")
def chat(req: ChatRequest):
    response_text = workflow.chat(req.user_id, req.message)
    return {"response": response_text}

@app.post("/api/extract")
def extract_knowledge():
    # Hardcoded path for demo
    file_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "data", "sample_mis.txt"))
    return workflow.extract_knowledge(file_path)

@app.post("/api/evaluate")
def evaluate(req: QuizRequest):
    return workflow.evaluate_quiz(req.user_id, req.topic, req.question, req.answer)

@app.post("/api/update_path")
def update_path(req: UpdatePathRequest):
    return workflow.update_learning_path(req.user_id, req.completed_node_id, req.score)

@app.get("/api/graph")
def get_graph():
    return workflow.get_knowledge_graph()

@app.get("/health")
def health_check():
    return {"status": "ok", "mode": "mock"}

# Mount Static Files (Frontend)
# Ensure the directory exists
frontend_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "frontend"))
if not os.path.exists(frontend_path):
    os.makedirs(frontend_path)

app.mount("/", StaticFiles(directory=frontend_path, html=True), name="frontend")

@app.on_event("shutdown")
def shutdown_event():
    db.close()

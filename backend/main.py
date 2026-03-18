import os
from dotenv import load_dotenv
from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import shutil

load_dotenv()

from backend.graph import app_graph
from backend.tools.parser import parse_resume

app = FastAPI(title="Placement Intelligence API")

# Add basic CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class AnalyzeRequest(BaseModel):
    resume_text: str

@app.post("/analyze_text")
async def analyze_text(request: AnalyzeRequest):
    # Initialize the state
    initial_state = {
        "resume_text": request.resume_text
    }
    
    # Invoke LangGraph
    final_state = app_graph.invoke(initial_state)
    
    # Return formatted JSON response matching specification
    return {
        "resume_skills": final_state.get("resume_skills", []),
        "job_roles": final_state.get("job_roles", []),
        "matched_skills": final_state.get("matched_skills", []),
        "missing_skills": final_state.get("missing_skills", []),
        "readiness_score": final_state.get("readiness_score", 0),
        "learning_path": final_state.get("learning_path", []),
        "questions": final_state.get("questions", []),
        "answers": final_state.get("answers", [])
    }

@app.post("/analyze_file")
async def analyze_file(
    file: UploadFile = File(...), 
    target_role: str = Form(None)
):
    # Save the file temporarily
    temp_path = f"temp_{file.filename}"
    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    # Extract text
    resume_text = parse_resume(temp_path)
    
    # Remove temp file
    if os.path.exists(temp_path):
        os.remove(temp_path)
        
    initial_state = {
        "resume_text": resume_text,
        "target_role": target_role or ""
    }
    
    final_state = app_graph.invoke(initial_state)
    
    return {
        "resume_skills": final_state.get("resume_skills", []),
        "recommended_roles": final_state.get("recommended_roles", []),
        "job_roles": final_state.get("job_roles", []),
        "matched_skills": final_state.get("matched_skills", []),
        "missing_skills": final_state.get("missing_skills", []),
        "readiness_score": final_state.get("readiness_score", 0),
        "learning_path": final_state.get("learning_path", []),
        "questions": final_state.get("questions", []),
        "answers": final_state.get("answers", [])
    }

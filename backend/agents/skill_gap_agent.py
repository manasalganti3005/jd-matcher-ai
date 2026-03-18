from backend.models.state import AgentState
from backend.tools.dataset import load_jobs_dataset

def skill_gap_node(state: AgentState):
    print("Thought: comparing resume skills vs recommended job skills")
    
    target_role = state.get("target_role", "").strip()
    if target_role and state.get("target_role_skills"):
        top_role = target_role
        job_skills = state.get("target_role_skills", [])
        print(f"Action: analyzing gaps for user-defined target role: {top_role}")
    else:
        recommended = state.get("recommended_roles", [])
        if not recommended:
            return {"matched_skills": [], "missing_skills": []}
        
        top_role = recommended[0]
        jobs = load_jobs_dataset()
        job_skills = []
        
        for job in jobs:
            if job["role"] == top_role:
                job_skills = job["skills"]
                break
                
        print(f"Action: analyzing gaps for recommended role: {top_role}")
        
    resume_skills_lower = [s.lower() for s in state.get("resume_skills", [])]
    job_skills_lower = [s.lower() for s in job_skills]
    
    matched = [s for s in job_skills if s.lower() in resume_skills_lower]
    missing = [s for s in job_skills if s.lower() not in resume_skills_lower]
    
    print(f"Observation: matched = {matched}, missing = {missing}")
    return {
        "matched_skills": matched,
        "missing_skills": missing
    }

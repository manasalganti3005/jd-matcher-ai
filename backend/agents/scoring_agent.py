from backend.models.state import AgentState

def scoring_node(state: AgentState):
    print("Thought: computing readiness score based on skill gaps")
    matched = state.get("matched_skills", [])
    missing = state.get("missing_skills", [])
    
    total = len(matched) + len(missing)
    if total == 0:
        score = 0
    else:
        score = (len(matched) / total) * 100
        
    print(f"Observation: readiness score = {score}%")
    return {"readiness_score": round(score, 2)}

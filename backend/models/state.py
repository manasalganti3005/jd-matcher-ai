from typing import TypedDict, List

class AgentState(TypedDict):
    target_role: str
    target_role_skills: List[str]
    resume_text: str
    resume_skills: List[str]
    resume_projects: List[str]
    resume_experience: List[str]
    job_roles: List[str]
    matched_skills: List[str]
    missing_skills: List[str]
    readiness_score: float
    recommended_roles: List[str]
    learning_path: List[str]
    questions: List[str]
    answers: List[str]

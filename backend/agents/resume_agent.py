import json
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from backend.models.state import AgentState

def resume_analysis_node(state: AgentState):
    print("Thought: extracting resume skills")
    print("Action: calling LLM to parse resume text")
    
    llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)
    prompt = PromptTemplate.from_template(
        "Extract the core technical skills, projects, and top experience keywords from the following resume text. "
        "Return the output as a JSON object with keys 'skills' (list of strings), 'projects' (list of strings), 'experience' (list of strings). "
        "Only output valid JSON, no markdown formatting or backticks, just the raw JSON.\n\nResume:\n{resume_text}"
    )
    chain = prompt | llm
    res = chain.invoke({"resume_text": state["resume_text"]})
    
    try:
        content = res.content.strip()
        if content.startswith("```json"):
            content = content[7:-3]
        parsed = json.loads(content)
        skills = parsed.get("skills", [])
        projects = parsed.get("projects", [])
        experience = parsed.get("experience", [])
    except Exception as e:
        print(f"Error parsing JSON: {e}")
        skills = []
        projects = []
        experience = []
        
    print(f"Observation: skills found = {skills}")
        
    return {
        "resume_skills": skills,
        "resume_projects": projects,
        "resume_experience": experience
    }

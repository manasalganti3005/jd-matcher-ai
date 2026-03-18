import json
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from backend.models.state import AgentState
from backend.tools.dataset import load_jobs_dataset

def job_intelligence_node(state: AgentState):
    print("Thought: gathering job roles and required skills from intelligence store")
    
    target_role = state.get("target_role")
    target_skills = []
    
    if target_role:
        print(f"Action: Extracting standard skills for user-defined role: {target_role}")
        llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)
        prompt = PromptTemplate.from_template(
            "List the top 10 core technical skills and tools typically required for the role of '{target_role}'. "
            "Return the output as a JSON list of strings representing the skills. "
            "Only output the valid JSON array."
        )
        chain = prompt | llm
        try:
            res = chain.invoke({"target_role": target_role})
            content = res.content.strip()
            if content.startswith("```json"):
                content = content[7:-3]
            elif content.startswith("```"):
                content = content[3:-3]
            target_skills = json.loads(content)
            if not isinstance(target_skills, list):
                target_skills = [str(target_skills)]
        except Exception as e:
            print(f"Error parse JSON skills: {e}")
            target_skills = ["Python", "SQL", "Communication", "Problem Solving"]
            
        print(f"Observation: Found {len(target_skills)} skills for {target_role}")
        
    print("Action: loading job dataset")
    jobs = load_jobs_dataset()
    roles = [job["role"] for job in jobs]
    print(f"Observation: found {len(roles)} job roles in dataset")
    
    return {
        "job_roles": roles,
        "target_role_skills": target_skills
    }

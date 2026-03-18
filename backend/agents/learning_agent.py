import json
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from backend.models.state import AgentState

def learning_path_node(state: AgentState):
    print("Thought: generating learning roadmap for missing skills")
    missing = state.get("missing_skills", [])
    
    target_role = state.get("target_role", "").strip()
    if target_role:
        role = target_role
    else:
        role = state.get("recommended_roles", ["Software Engineer"])[0] if state.get("recommended_roles") else "Software Engineer"
        
    if not missing:
        return {"learning_path": ["You have all the required skills for the top role!"]}
        
    print(f"Action: calling LLM for learning path on {missing}")
    llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.3)
    prompt = PromptTemplate.from_template(
        "Generate a concise, ordered learning roadmap to acquire the following missing skills for a {role} role: {skills}. "
        "Return the output as a JSON list of strings, where each string is a step in the roadmap. Only output valid JSON array."
        "\n\nSkills to learn:\n{skills}"
    )
    chain = prompt | llm
    skills_str = ", ".join(missing)
    res = chain.invoke({"role": role, "skills": skills_str})
    
    try:
        content = res.content.strip()
        if content.startswith("```json"):
            content = content[7:-3]
        learning_path = json.loads(content)
        if not isinstance(learning_path, list):
            learning_path = [str(learning_path)]
    except Exception as e:
        print(f"Error parsing JSON: {e}")
        learning_path = ["Study the missing skills.", f"Review {skills_str}"]
        
    print(f"Observation: generated path of length {len(learning_path)}")
    return {"learning_path": learning_path}

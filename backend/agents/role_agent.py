from backend.models.state import AgentState
from backend.tools.dataset import load_jobs_dataset
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def role_recommendation_node(state: AgentState):
    print("Thought: predicting best roles based on resume skills")
    skills_text = " ".join(state.get("resume_skills", []))
    jobs = load_jobs_dataset()
    
    if not skills_text or not jobs:
        return {"recommended_roles": []}
    
    # Simple similarity based recommendation
    docs = [skills_text] + [" ".join(j["skills"]) for j in jobs]
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(docs)
    
    # Compare first doc (resume) with the rest (jobs)
    similarities = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:]).flatten()
    top_indices = similarities.argsort()[-3:][::-1]
    
    recommended = [jobs[i]["role"] for i in top_indices]
    print(f"Observation: Recommended top roles: {recommended}")
    
    return {"recommended_roles": recommended}

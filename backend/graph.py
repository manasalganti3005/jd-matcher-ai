from langgraph.graph import StateGraph, START, END
from backend.models.state import AgentState
from backend.agents.resume_agent import resume_analysis_node
from backend.agents.job_agent import job_intelligence_node
from backend.agents.role_agent import role_recommendation_node
from backend.agents.skill_gap_agent import skill_gap_node
from backend.agents.scoring_agent import scoring_node
from backend.agents.learning_agent import learning_path_node
from backend.agents.question_agent import question_generation_node

def build_graph():
    graph = StateGraph(AgentState)
    
    graph.add_node("resume_parser", resume_analysis_node)
    graph.add_node("job_matcher", job_intelligence_node)
    graph.add_node("role_recommender", role_recommendation_node)
    graph.add_node("skill_gap_analyzer", skill_gap_node)
    graph.add_node("scorer", scoring_node)
    graph.add_node("learning_path", learning_path_node)
    graph.add_node("question_generator", question_generation_node)

    graph.add_edge(START, "resume_parser")
    graph.add_edge("resume_parser", "job_matcher")
    graph.add_edge("job_matcher", "role_recommender")
    graph.add_edge("role_recommender", "skill_gap_analyzer")
    
    # Fan out to parallel execution
    graph.add_edge("skill_gap_analyzer", "scorer")
    graph.add_edge("skill_gap_analyzer", "learning_path")
    graph.add_edge("skill_gap_analyzer", "question_generator")
    
    graph.add_edge("scorer", END)
    graph.add_edge("learning_path", END)
    graph.add_edge("question_generator", END)
    
    return graph.compile()

app_graph = build_graph()

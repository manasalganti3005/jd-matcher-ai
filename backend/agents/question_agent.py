from backend.models.state import AgentState
from backend.tools.dataset import load_interview_questions
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import random

def question_generation_node(state: AgentState):
    print("Thought: generating interview questions from intelligence dataset")
    missing_skills = state.get("missing_skills", [])
    matched_skills = state.get("matched_skills", [])
    
    topics = missing_skills + matched_skills
    if not topics:
        topics = ["Python", "General Software Engineering"]
        
    questions_dataset = load_interview_questions()
    
    selected_questions = []
    selected_answers = []
    
    print(f"Action: selecting questions based on topics {topics}")
    # Very simple keyword matching for speed instead of full vector search for few items
    for topic in topics:
        topic_lower = topic.lower()
        candidates = [q for q in questions_dataset if topic_lower in q['topic'].lower() or topic_lower in q['question'].lower()]
        if candidates:
            chosen = random.choice(candidates)
            selected_questions.append(chosen['question'])
            selected_answers.append(chosen['answer'])
    
    # If not enough questions, add some random ones
    if len(selected_questions) < 3 and questions_dataset:
        for _ in range(3 - len(selected_questions)):
            chosen = random.choice(questions_dataset)
            selected_questions.append(chosen['question'])
            selected_answers.append(chosen['answer'])
            
    # Deduplicate
    final_q = []
    final_a = []
    for q, a in zip(selected_questions, selected_answers):
        if q not in final_q:
            final_q.append(q)
            final_a.append(a)

    print(f"Observation: generated {len(final_q)} questions")
    return {
        "questions": final_q,
        "answers": final_a
    }

import os
import json
import pandas as pd

# Dummy data as fallback
MOCK_JOBS = [
    {"role": "Software Engineer", "skills": ["Python", "Machine Learning", "FastAPI", "React", "SQL"]},
    {"role": "Data Scientist", "skills": ["Python", "SQL", "Machine Learning", "Pandas", "Statistics"]},
    {"role": "Frontend Developer", "skills": ["React", "JavaScript", "HTML", "CSS", "UI/UX"]},
    {"role": "Backend Engineer", "skills": ["Python", "Django", "FastAPI", "PostgreSQL", "Docker", "AWS"]},
    {"role": "AI Engineer", "skills": ["Python", "PyTorch", "TensorFlow", "LangChain", "LLMs", "NLP"]}
]

MOCK_QUESTIONS = [
    {"topic": "Python", "question": "What are Python decorators?", "answer": "Decorators are a very powerful and useful tool in Python since it allows programmers to modify the behavior of a function or class."},
    {"topic": "Machine Learning", "question": "What is overfitting?", "answer": "Overfitting is a modeling error in statistics that occurs when a function is too closely fit to a limited set of data points."},
    {"topic": "React", "question": "Explain Virtual DOM in React.", "answer": "The Virtual DOM is a lightweight copy of the actual DOM, which React uses to optimize updates by comparing changes before actual rendering."},
    {"topic": "SQL", "question": "What is an inner join?", "answer": "An inner join focuses on the commonality between two tables. It selects records that have matching values in both tables."},
    {"topic": "FastAPI", "question": "Why is FastAPI considered fast?", "answer": "FastAPI is built on Starlette and Pydantic, enabling high performance, asynchronous request handling, and fast data validation."}
]

def load_jobs_dataset() -> list[dict]:
    """
    Attempts to load kaggle datasets if present, otherwise returns mock data.
    """
    # For a real implementation, we could read from data/jobs.csv
    return MOCK_JOBS

def load_interview_questions() -> list[dict]:
    """
    Attempts to load interview questions from Kaggle/local, otherwise returns mock.
    """
    return MOCK_QUESTIONS

def load_data_into_memory(memory_store):
    """Loads all dummy datasets into the provided memory store for similarity search."""
    jobs = load_jobs_dataset()
    for job in jobs:
        # Document is the skills, metadata is the role
        doc_text = f"Role: {job['role']} | Skills: {', '.join(job['skills'])}"
        memory_store.add_documents([doc_text], [job])
        
    questions = load_interview_questions()
    for q in questions:
        doc_text = f"Topic: {q['topic']} | Question: {q['question']}"
        memory_store.add_documents([doc_text], [q])
        
    print("Datasets loaded into memory.")

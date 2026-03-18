import sys
import traceback
from dotenv import load_dotenv
load_dotenv()
from backend.graph import app_graph

def test():
    state = {
        "resume_text": "Experienced Software Engineer with 5 years in Python, FastAPI, React, SQL, AWS, Docker."
    }
    try:
        final = app_graph.invoke(state)
        print("SUCCESS")
    except Exception as e:
        print("ERROR OCCURRED")
        traceback.print_exc()

if __name__ == "__main__":
    test()

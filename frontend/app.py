import streamlit as st
import requests
import time

API_URL = "http://localhost:8000/analyze_file"

st.set_page_config(page_title="AI Placement Intelligence", layout="wide", page_icon="🧠")

st.title("🧠 Multi-Agent AI Placement Intelligence System")
st.markdown("Upload your resume and let our AI agents analyze your profile, match you with top roles, find skill gaps, and prepare you for interviews!")

with st.sidebar:
    st.header("1. Upload Resume")
    uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")
    
    st.header("2. Target Job Role (Optional)")
    target_role = st.text_input("e.g. Frontend Developer, Data Scientist")
    st.caption("Leave empty to let our AI recommend the best role for you.")
    
    st.header("3. Analyze")
    analyze_button = st.button("Start AI Agents 🚀", type="primary")

if analyze_button and uploaded_file is not None:
    with st.spinner("Agents are thinking (Parsing, Modeling, Matching, Generating)..."):
        # Send to FastAPI
        files = {"file": (uploaded_file.name, uploaded_file.getvalue(), "application/pdf")}
        data_payload = {"target_role": target_role}
        try:
            response = requests.post(API_URL, files=files, data=data_payload)
            if response.status_code == 200:
                data = response.json()
                
                # --- UI Layout ---
                st.success("Analysis Complete!")
                
                col1, col2 = st.columns(2)
                
                with col1:
                    st.subheader("📝 Extracted Resume Skills")
                    st.write(", ".join(data.get("resume_skills", [])) or "None found")
                    
                    st.subheader("🎯 Recommended Roles")
                    if target_role:
                        st.markdown(f"**Target Role:** {target_role}")
                        st.markdown("**Other Recommendations:**")
                    for role in data.get("recommended_roles", []):
                        st.markdown(f"- **{role}**")
                        
                    st.subheader("📊 Readiness Score")
                    score = data.get("readiness_score", 0)
                    st.progress(int(score) / 100, text=f"{score}% Ready for Top Role")
                
                with col2:
                    st.subheader("✅ Matched Skills")
                    st.write(", ".join(data.get("matched_skills", [])) or "None")
                    
                    st.subheader("⚠️ Missing Skills")
                    st.write(", ".join(data.get("missing_skills", [])) or "None. You're fully equipped!")
                
                st.divider()
                
                st.subheader("📚 Learning Path")
                for step in data.get("learning_path", []):
                    st.info(step)
                
                st.divider()
                
                st.subheader("💬 Generated Interview Questions")
                questions = data.get("questions", [])
                answers = data.get("answers", [])
                
                for idx, (q, a) in enumerate(zip(questions, answers)):
                    with st.expander(f"Q{idx+1}: {q}"):
                        st.write("**Suggested Answer / Concept:**")
                        st.write(a)
            else:
                st.error(f"Error from API: {response.text}")
        except requests.exceptions.ConnectionError:
            st.error("Could not connect to the Backend API. Make sure it's running on port 8000.")
elif analyze_button and uploaded_file is None:
    st.warning("Please upload a resume first.")

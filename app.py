import streamlit as st
import os
from dotenv import load_dotenv
from assistant import AICodeAssistant

# Load environment variables
load_dotenv()
API_KEY = os.getenv("OPENAI_API_KEY")

# Initialize session state
if "assistant" not in st.session_state:
    st.session_state.assistant = AICodeAssistant(api_key=API_KEY)

if "history" not in st.session_state:
    st.session_state.history = []

# Streamlit UI
st.set_page_config(page_title="AI Coding Assistant", layout="wide")
st.title("🤖 AI Coding Assistant")
st.markdown("Generate code, explain code, detect bugs, optimize, and more!")

# Sidebar
with st.sidebar:
    st.header("⚙️ Settings")
    task_type = st.radio(
        "Select Task:",
        [
            "Generate Code",
            "Explain Code",
            "Detect Bugs",
            "Optimize Code",
            "Convert Code",
            "Generate Documentation",
            "Generate Unit Tests"
        ]
    )
    
    model = st.selectbox("Model:", ["gpt-4", "gpt-3.5-turbo"])
    temperature = st.slider("Temperature (Creativity):", 0.0, 1.0, 0.7)
    
    st.divider()
    st.header("📋 History")
    if st.button("Clear History"):
        st.session_state.history = []
        st.rerun()

# Main content area
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("Input")
    
    if task_type == "Generate Code":
        user_input = st.text_area(
            "Describe what code you want to generate:",
            height=150,
            placeholder="e.g., Write a Python function to check if a number is prime"
        )
        language = st.selectbox("Programming Language:", ["Python", "JavaScript", "Java", "C++", "SQL"])
    
    elif task_type == "Explain Code":
        user_input = st.text_area(
            "Paste code to explain:",
            height=150,
            placeholder="Paste your code here..."
        )
        language = None
    
    elif task_type == "Detect Bugs":
        user_input = st.text_area(
            "Paste code to debug:",
            height=150,
            placeholder="Paste your buggy code here..."
        )
        language = st.selectbox("Programming Language:", ["Python", "JavaScript", "Java", "C++", "SQL"])
    
    elif task_type == "Optimize Code":
        user_input = st.text_area(
            "Paste code to optimize:",
            height=150,
            placeholder="Paste your code here..."
        )
        language = st.selectbox("Programming Language:", ["Python", "JavaScript", "Java", "C++", "SQL"])
    
    elif task_type == "Convert Code":
        user_input = st.text_area(
            "Paste code to convert:",
            height=150,
            placeholder="Paste your code here..."
        )
        source_lang = st.selectbox("From Language:", ["Python", "JavaScript", "Java", "C++", "SQL"])
        target_lang = st.selectbox("To Language:", ["Python", "JavaScript", "Java", "C++", "SQL"])
    
    elif task_type == "Generate Documentation":
        user_input = st.text_area(
            "Paste code to document:",
            height=150,
            placeholder="Paste your code here..."
        )
        language = None
    
    elif task_type == "Generate Unit Tests":
        user_input = st.text_area(
            "Paste code for test generation:",
            height=150,
            placeholder="Paste your code here..."
        )
        language = st.selectbox("Programming Language:", ["Python", "JavaScript", "Java"])

with col2:
    st.subheader("Output")
    
    if st.button("🚀 Process", use_container_width=True):
        with st.spinner("Processing..."):
            try:
                if task_type == "Generate Code":
                    result = st.session_state.assistant.generate_code(
                        user_input, language, temperature
                    )
                
                elif task_type == "Explain Code":
                    result = st.session_state.assistant.explain_code(
                        user_input, temperature
                    )
                
                elif task_type == "Detect Bugs":
                    result = st.session_state.assistant.detect_bugs(
                        user_input, language, temperature
                    )
                
                elif task_type == "Optimize Code":
                    result = st.session_state.assistant.optimize_code(
                        user_input, language, temperature
                    )
                
                elif task_type == "Convert Code":
                    result = st.session_state.assistant.convert_code(
                        user_input, source_lang, target_lang, temperature
                    )
                
                elif task_type == "Generate Documentation":
                    result = st.session_state.assistant.generate_documentation(
                        user_input, temperature
                    )
                
                elif task_type == "Generate Unit Tests":
                    result = st.session_state.assistant.generate_unit_tests(
                        user_input, language, temperature
                    )
                
                # Display result
                st.code(result, language="python" if task_type != "Convert Code" else target_lang.lower())
                
                # Add to history
                st.session_state.history.append({
                    "task": task_type,
                    "input": user_input[:100] + "...",
                    "output": result[:100] + "..."
                })
                
                st.success("✅ Task completed!")
            
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")

# Display history
if st.session_state.history:
    st.divider()
    st.subheader("📜 Recent Tasks")
    for i, item in enumerate(reversed(st.session_state.history[-5:])):
        with st.expander(f"{item['task']} - Task {len(st.session_state.history) - i}"):
            st.write(f"**Input:** {item['input']}")
            st.write(f"**Output:** {item['output']}")

st.divider()
st.markdown("""
### 🌟 Features
✅ Generate Code | 🔍 Explain Code | 🐞 Detect Bugs | ⚡ Optimize Code | 🔄 Convert Code | 📝 Generate Docs | ✔️ Generate Tests
""")

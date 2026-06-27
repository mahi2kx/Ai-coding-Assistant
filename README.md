<<<<<<< HEAD
# 🤖 AI Coding Assistant

An intelligent AI-powered coding assistant built with Python, OpenAI's GPT, and Streamlit. It can generate code, explain code, detect bugs, optimize performance, convert between languages, and more.

## ✨ Features

✅ **Generate Code** - Write code from natural language descriptions  
✅ **Explain Code** - Understand what any code does in simple language  
✅ **Detect Bugs** - Find bugs and get suggestions for fixes  
✅ **Optimize Code** - Improve performance and readability  
✅ **Convert Code** - Translate code between programming languages  
✅ **Generate Documentation** - Create docstrings and documentation  
✅ **Generate Unit Tests** - Automatically create test cases  
✅ **Code Review** - Review pull requests and code changes  
✅ **Complexity Analysis** - Analyze time and space complexity  

## 🛠️ Tech Stack

- **Python 3.9+**
- **OpenAI API** (GPT-4 / GPT-3.5-turbo)
- **Streamlit** - Web interface
- **python-dotenv** - Environment variables

## 📋 Prerequisites

1. Python 3.9 or higher
2. OpenAI API Key ([Get one here](https://platform.openai.com/api-keys))
3. pip (Python package manager)

## 🚀 Quick Start

### 1. Clone or Download the Project
```bash
git clone <repository-url>
cd ai-coding-assistant
```

### 2. Create Virtual Environment
```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Set Up API Key
```bash
# Copy the example file
cp .env.example .env

# Edit .env and add your OpenAI API key
OPENAI_API_KEY=sk-your-api-key-here
```

### 5. Run the Application
```bash
streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`

## 📖 Usage Guide

### Generate Code
1. Select "Generate Code" from the sidebar
2. Describe what code you want in natural language
3. Choose programming language
4. Click "Process"
5. Get instant, production-ready code

**Example:**
```
Input: Write a Python function to check if a number is prime
Output: A complete, well-commented prime-checking function
```

### Explain Code
1. Select "Explain Code"
2. Paste any code snippet
3. Click "Process"
4. Get a step-by-step explanation

**Example:**
```
Input: for i in range(5): print(i)
Output: This loop runs 5 times (i = 0 to 4) and prints each number
```

### Detect Bugs
1. Select "Detect Bugs"
2. Paste code you suspect has issues
3. Select programming language
4. Get detailed bug reports with fixes

### Optimize Code
1. Select "Optimize Code"
2. Paste your code
3. Get suggestions for performance improvements
4. Receive optimized version

### Convert Code
1. Select "Convert Code"
2. Paste code to convert
3. Choose source and target languages
4. Get converted code with same functionality

### Generate Documentation
1. Select "Generate Documentation"
2. Paste your code
3. Get comprehensive docstrings and documentation

### Generate Unit Tests
1. Select "Generate Unit Tests"
2. Paste your code
3. Choose programming language
4. Get complete test suite with edge cases

## 📁 Project Structure

```
ai-coding-assistant/
├── app.py                    # Main Streamlit application
├── assistant.py              # Core AI logic and prompts
├── requirements.txt          # Python dependencies
├── .env.example              # Environment template
├── .env                      # Your API key (keep secret!)
├── README.md                 # This file
└── screenshots/              # App screenshots (optional)
```

## 🔑 Key Functions in assistant.py

```python
# Generate code from description
generate_code(description, language, temperature)

# Explain existing code
explain_code(code, temperature)

# Detect bugs in code
detect_bugs(code, language, temperature)

# Suggest optimizations
optimize_code(code, language, temperature)

# Convert between languages
convert_code(code, source_lang, target_lang, temperature)

# Generate documentation
generate_documentation(code, temperature)

# Create unit tests
generate_unit_tests(code, language, temperature)

# Analyze complexity
analyze_code_complexity(code, temperature)

# Review pull requests
review_pull_request(code_diff, temperature)
```

## ⚙️ Configuration Options

### Temperature Setting
- **0.0 - 0.3**: Deterministic, focused (best for code generation)
- **0.4 - 0.7**: Balanced (default, good for most tasks)
- **0.8 - 1.0**: Creative, varied (exploration and brainstorming)

### Supported Languages
- Python
- JavaScript
- Java
- C++
- SQL

## 🔒 Security Best Practices

1. **Never commit `.env` file** - Keep API keys secret
2. **Use environment variables** - Don't hardcode API keys
3. **Validate user input** - Always validate code input
4. **Limit API usage** - Monitor your OpenAI API usage
5. **Use .gitignore** - Add `.env` to `.gitignore`

## 📊 API Pricing

OpenAI API pricing varies by model:
- GPT-4: $0.03/1K input tokens, $0.06/1K output tokens
- GPT-3.5-turbo: $0.0005/1K input tokens, $0.0015/1K output tokens

Monitor usage on [OpenAI Platform](https://platform.openai.com/account/usage)

## 🚀 Deployment

### Deploy on Streamlit Cloud
```bash
# Create GitHub repository
git init
git add .
git commit -m "Initial commit"
git push origin main

# Go to https://streamlit.io/cloud
# Connect your GitHub repo
# Deploy!
```

### Deploy on Hugging Face Spaces
1. Create new Space on Hugging Face
2. Upload files
3. Add API key in Settings/Secrets
4. App deploys automatically

### Deploy on Railway/Render
1. Connect GitHub repository
2. Add OPENAI_API_KEY environment variable
3. Deploy with `streamlit run app.py`

## 🐛 Troubleshooting

### "Invalid API Key" Error
- Check your OpenAI API key in `.env`
- Ensure key has proper permissions
- Regenerate key if needed on OpenAI dashboard

### "OpenAI API Error"
- Check internet connection
- Verify API key is valid
- Check OpenAI API status page

### Streamlit Not Found
```bash
# Reinstall streamlit
pip install --upgrade streamlit
```

### Port Already in Use
```bash
# Use different port
streamlit run app.py --server.port 8502
```

## 🎯 Advanced Features

### Custom Prompts
Edit `assistant.py` to customize prompts for your needs:
```python
def custom_task(self, code: str, temperature: float = 0.7) -> str:
    prompt = "Your custom prompt here"
    return self._call_openai(prompt, temperature)
```

### Add to app.py sidebar:
```python
elif task_type == "Custom Task":
    result = st.session_state.assistant.custom_task(user_input, temperature)
```

## 📚 Interview Questions & Answers

**Q: What is prompt engineering?**  
A: Designing effective instructions that guide LLMs to produce accurate, relevant responses.

**Q: Why are LLMs effective for code generation?**  
A: Trained on massive code/documentation collections, understanding patterns and best practices.

**Q: Can AI replace developers?**  
A: No. It accelerates development but developers validate, integrate, and maintain solutions.

**Q: How to improve AI-generated code quality?**  
A: Clear prompts, context, coding standards, validation with tests and reviews.

## 🤝 Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

MIT License - See LICENSE file

## 🌟 If You Found This Helpful

⭐ Star this repository  
🔗 Share with other developers  
💬 Leave feedback and suggestions  

## 📧 Support & Questions

For issues, questions, or suggestions:
- Open an issue on GitHub
- Check existing documentation
- Review troubleshooting section

## 🚀 Next Steps

1. **Generate Code** - Try your first code generation
2. **Explain Code** - Paste existing code to understand
3. **Detect Bugs** - Find and fix issues
4. **Customize** - Modify prompts for your needs
5. **Deploy** - Share with your team

---

**Happy Coding! 🎉**

Built with ❤️ for developers
=======
# Ai-coding-Assistant
AI-powered coding assistant using Python, OpenAI GPT, and Streamlit
>>>>>>> da96becb11362b585ff026e38e670b8b157165c4

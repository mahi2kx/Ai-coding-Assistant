# 🎯 Advanced Usage Guide

## Using the Assistant Programmatically

You can import and use the `AICodeAssistant` class directly in your Python scripts:

```python
from assistant import AICodeAssistant
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("OPENAI_API_KEY")

# Initialize assistant
assistant = AICodeAssistant(api_key=API_KEY)

# Example 1: Generate code
code = assistant.generate_code(
    "Create a function to find the longest substring without repeating characters",
    language="Python",
    temperature=0.5
)
print(code)

# Example 2: Explain code
explanation = assistant.explain_code(
    """
    def fibonacci(n):
        if n <= 1:
            return n
        return fibonacci(n-1) + fibonacci(n-2)
    """
)
print(explanation)

# Example 3: Detect bugs
bugs = assistant.detect_bugs(
    """
    def divide(a, b):
        return a / b
    """,
    language="Python"
)
print(bugs)

# Example 4: Optimize code
optimized = assistant.optimize_code(
    """
    def sum_list(lst):
        total = 0
        for item in lst:
            total = total + item
        return total
    """,
    language="Python"
)
print(optimized)

# Example 5: Convert code
js_code = assistant.convert_code(
    """
    def greet(name):
        return f"Hello, {name}!"
    """,
    source_lang="Python",
    target_lang="JavaScript"
)
print(js_code)

# Example 6: Generate documentation
docs = assistant.generate_documentation(
    """
    def merge_sorted_arrays(arr1, arr2):
        result = []
        i, j = 0, 0
        while i < len(arr1) and j < len(arr2):
            if arr1[i] <= arr2[j]:
                result.append(arr1[i])
                i += 1
            else:
                result.append(arr2[j])
                j += 1
        result.extend(arr1[i:])
        result.extend(arr2[j:])
        return result
    """
)
print(docs)

# Example 7: Generate tests
tests = assistant.generate_unit_tests(
    """
    def is_palindrome(s):
        s = s.replace(" ", "").lower()
        return s == s[::-1]
    """,
    language="Python"
)
print(tests)

# Example 8: Analyze complexity
complexity = assistant.analyze_code_complexity(
    """
    def bubble_sort(arr):
        n = len(arr)
        for i in range(n):
            for j in range(0, n-i-1):
                if arr[j] > arr[j+1]:
                    arr[j], arr[j+1] = arr[j+1], arr[j]
        return arr
    """
)
print(complexity)

# Example 9: Review code
review = assistant.review_pull_request(
    """
    - def old_function(x):
    + def improved_function(x: int) -> int:
            if x < 0:
                return -1
    +       elif x == 0:
    +           return 0
            return x * 2
    """
)
print(review)
```

## Customizing Prompts

Edit `assistant.py` to customize prompts for specific use cases:

```python
def my_custom_task(self, code: str, language: str, temperature: float = 0.7) -> str:
    """Custom task for specific requirements"""
    prompt = f"""
    You are an expert {language} developer. 
    Analyze this code for [YOUR SPECIFIC REQUIREMENT]:
    
    ```
    {code}
    ```
    
    Provide detailed analysis focusing on [YOUR FOCUS AREA].
    """
    return self._call_openai(prompt, temperature)
```

Then add to `app.py`:
```python
elif task_type == "My Custom Task":
    result = st.session_state.assistant.my_custom_task(user_input, language, temperature)
```

## Batch Processing

Process multiple files automatically:

```python
import os
from assistant import AICodeAssistant

assistant = AICodeAssistant(api_key="YOUR_KEY")

# Process all Python files in a directory
for filename in os.listdir("./code_samples"):
    if filename.endswith(".py"):
        with open(f"./code_samples/{filename}", "r") as f:
            code = f.read()
        
        # Generate explanation
        explanation = assistant.explain_code(code)
        
        # Save explanation
        with open(f"./explanations/{filename}.md", "w") as f:
            f.write(f"# {filename}\n\n{explanation}")
        
        print(f"✅ Processed {filename}")
```

## API Integration

Integrate with external services:

```python
import requests
import json

def send_to_analytics(task_type, input_length, output_length):
    """Send analytics data"""
    data = {
        "task": task_type,
        "input_tokens": input_length,
        "output_tokens": output_length,
        "timestamp": datetime.now().isoformat()
    }
    requests.post("https://your-analytics.com/api/log", json=data)

# Call in app.py after processing
send_to_analytics(task_type, len(user_input), len(result))
```

## Temperature Guide

Different temperature values for different tasks:

```python
# Code generation - precise, consistent output
code = assistant.generate_code(description, language, temperature=0.3)

# Code explanation - clear, focused explanation
explanation = assistant.explain_code(code, temperature=0.5)

# Bug detection - thorough, considering edge cases
bugs = assistant.detect_bugs(code, language, temperature=0.6)

# Optimization suggestions - creative ideas
optimizations = assistant.optimize_code(code, language, temperature=0.8)

# Testing - comprehensive test cases
tests = assistant.generate_unit_tests(code, language, temperature=0.7)
```

## Error Handling

Implement robust error handling:

```python
from assistant import AICodeAssistant
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

assistant = AICodeAssistant(api_key=API_KEY)

try:
    result = assistant.generate_code(
        description="Your prompt",
        language="Python",
        temperature=0.7
    )
    logger.info("Code generation successful")
except Exception as e:
    logger.error(f"Code generation failed: {str(e)}")
    # Handle error appropriately
```

## Performance Optimization

Cache results to reduce API calls:

```python
from functools import lru_cache

@lru_cache(maxsize=128)
def get_cached_explanation(code: str) -> str:
    """Cache explanations to avoid duplicate API calls"""
    return assistant.explain_code(code)

# Use the cached version
explanation = get_cached_explanation(code)
```

## Monitoring & Logging

Track API usage:

```python
import time
from datetime import datetime

class LoggingAssistant(AICodeAssistant):
    def __init__(self, api_key: str):
        super().__init__(api_key)
        self.usage_log = []
    
    def _call_openai(self, prompt: str, temperature: float = 0.7) -> str:
        start_time = time.time()
        result = super()._call_openai(prompt, temperature)
        
        self.usage_log.append({
            "timestamp": datetime.now().isoformat(),
            "prompt_length": len(prompt),
            "response_length": len(result),
            "duration": time.time() - start_time
        })
        
        return result
    
    def get_usage_stats(self):
        """Get usage statistics"""
        total_prompts = len(self.usage_log)
        avg_duration = sum(u["duration"] for u in self.usage_log) / total_prompts
        total_tokens = sum(u["prompt_length"] + u["response_length"] for u in self.usage_log)
        
        return {
            "total_requests": total_prompts,
            "avg_duration_seconds": avg_duration,
            "total_tokens_processed": total_tokens
        }
```

## Testing the Assistant

Create unit tests for your custom implementations:

```python
import pytest
from assistant import AICodeAssistant

@pytest.fixture
def assistant():
    return AICodeAssistant(api_key="test-key")

def test_generate_code(assistant):
    code = assistant.generate_code(
        "Print hello world",
        language="Python",
        temperature=0.3
    )
    assert "print" in code.lower()
    assert len(code) > 0

def test_explain_code(assistant):
    explanation = assistant.explain_code("x = 5")
    assert len(explanation) > 0
```

## Production Deployment Tips

1. **Use async/await** for better performance:
```python
async def generate_code_async(description, language):
    # Implement async API call
    pass
```

2. **Implement rate limiting**:
```python
from ratelimit import limits, sleep_and_retry

@sleep_and_retry
@limits(calls=10, period=60)
def api_call(prompt):
    return assistant._call_openai(prompt)
```

3. **Use environment-specific configs**:
```python
import os
ENV = os.getenv("ENVIRONMENT", "development")

if ENV == "production":
    temperature = 0.3  # More consistent
    max_tokens = 1000
else:
    temperature = 0.7  # More flexible
    max_tokens = 2000
```

---

**Remember:** Always validate AI-generated code before using it in production!

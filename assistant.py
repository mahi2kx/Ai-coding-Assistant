import os
from openai import OpenAI

class AICodeAssistant:
    def __init__(self, api_key: str):
        self.client = OpenAI(api_key=api_key)
        self.model = "gpt-4"
    
    def _call_openai(self, prompt: str, temperature: float = 0.7) -> str:
        """Helper method to call OpenAI API"""
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=temperature,
                max_tokens=2000
            )
            return response.choices[0].message.content
        except Exception as e:
            raise Exception(f"OpenAI API Error: {str(e)}")
    
    def generate_code(self, description: str, language: str, temperature: float = 0.7) -> str:
        """Generate code from natural language description"""
        prompt = f"""
        You are an expert programming assistant. Generate clean, well-structured {language} code based on the following requirement:
        
        Requirement: {description}
        
        Requirements:
        - Write production-ready code
        - Include comments explaining key logic
        - Follow best practices and naming conventions
        - Include error handling where appropriate
        
        Return only the code, no explanations.
        """
        return self._call_openai(prompt, temperature)
    
    def explain_code(self, code: str, temperature: float = 0.7) -> str:
        """Explain what the given code does"""
        prompt = f"""
        Explain the following code in simple, easy-to-understand language. Break it down line by line if necessary:
        
        ```
        {code}
        ```
        
        Provide:
        1. Overall purpose of the code
        2. Step-by-step explanation
        3. Output example (if applicable)
        """
        return self._call_openai(prompt, temperature)
    
    def detect_bugs(self, code: str, language: str, temperature: float = 0.7) -> str:
        """Detect bugs in the provided code"""
        prompt = f"""
        You are a code review expert. Analyze the following {language} code for bugs, errors, and issues:
        
        ```
        {code}
        ```
        
        For each issue found, provide:
        1. Bug Description: What is wrong?
        2. Impact: What problems could this cause?
        3. Suggested Fix: How to fix it
        4. Fixed Code: Corrected version
        
        If no bugs found, state: "No bugs detected. Code looks good!"
        """
        return self._call_openai(prompt, temperature)
    
    def optimize_code(self, code: str, language: str, temperature: float = 0.7) -> str:
        """Suggest optimizations for the code"""
        prompt = f"""
        You are a performance optimization expert. Analyze the following {language} code and suggest optimizations:
        
        ```
        {code}
        ```
        
        Provide:
        1. Current Issues: What can be improved?
        2. Optimization Suggestions: Specific improvements
        3. Performance Impact: Expected improvements
        4. Optimized Code: The improved version
        
        Focus on: time complexity, space complexity, readability, and maintainability.
        """
        return self._call_openai(prompt, temperature)
    
    def convert_code(self, code: str, source_lang: str, target_lang: str, temperature: float = 0.7) -> str:
        """Convert code from one language to another"""
        prompt = f"""
        Convert the following {source_lang} code to {target_lang}, maintaining the same logic and functionality:
        
        ```
        {code}
        ```
        
        Requirements:
        - Preserve all functionality
        - Follow {target_lang} conventions and best practices
        - Include equivalent error handling
        - Use idiomatic patterns for {target_lang}
        
        Return only the converted code.
        """
        return self._call_openai(prompt, temperature)
    
    def generate_documentation(self, code: str, temperature: float = 0.7) -> str:
        """Generate documentation for the given code"""
        prompt = f"""
        Generate comprehensive documentation for the following code:
        
        ```
        {code}
        ```
        
        Include:
        1. Function/Class Description: What does it do?
        2. Parameters: Input parameters with types and descriptions
        3. Returns: What does it return?
        4. Examples: Usage examples
        5. Raises: Exceptions that might be raised
        6. Notes: Any important notes or edge cases
        
        Format as docstring compatible with the code's language.
        """
        return self._call_openai(prompt, temperature)
    
    def generate_unit_tests(self, code: str, language: str, temperature: float = 0.7) -> str:
        """Generate unit tests for the given code"""
        framework = "pytest" if language == "Python" else "jest" if language == "JavaScript" else "JUnit"
        
        prompt = f"""
        Generate comprehensive unit tests for the following {language} code using {framework}:
        
        ```
        {code}
        ```
        
        Requirements:
        - Test all major functions/methods
        - Include edge cases and boundary conditions
        - Test error scenarios
        - Use descriptive test names
        - Include setup/teardown if needed
        
        Return only the test code, properly formatted.
        """
        return self._call_openai(prompt, temperature)
    
    def analyze_code_complexity(self, code: str, temperature: float = 0.7) -> str:
        """Analyze the time and space complexity of the code"""
        prompt = f"""
        Analyze the time and space complexity of the following code:
        
        ```
        {code}
        ```
        
        Provide:
        1. Time Complexity: Big O notation
        2. Space Complexity: Big O notation
        3. Explanation: Why this complexity?
        4. Improvement Suggestions: How to improve it
        
        Be specific about best, average, and worst-case scenarios.
        """
        return self._call_openai(prompt, temperature)
    
    def review_pull_request(self, code_diff: str, temperature: float = 0.7) -> str:
        """Review code changes like a pull request reviewer"""
        prompt = f"""
        You are an experienced code reviewer. Review the following code changes:
        
        ```
        {code_diff}
        ```
        
        Provide feedback on:
        1. Code Quality: Is the code well-written?
        2. Best Practices: Does it follow best practices?
        3. Performance: Any performance concerns?
        4. Security: Any security issues?
        5. Testing: Is it properly tested?
        6. Documentation: Is it well-documented?
        
        End with an overall recommendation: APPROVE / REQUEST CHANGES / DISCUSS
        """
        return self._call_openai(prompt, temperature)

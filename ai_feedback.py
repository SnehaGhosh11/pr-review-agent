# src/ai_feedback.py
import os

try:
    from openai import OpenAI
    from openai import OpenAIError
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False

# Initialize client only if OPENAI_API_KEY is set
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if OPENAI_AVAILABLE and OPENAI_API_KEY:
    client = OpenAI(api_key=OPENAI_API_KEY)
else:
    client = None

def get_ai_feedback(code, file_name=""):
    """
    Get AI code review feedback.
    If OpenAI API is unavailable or quota exceeded, fallback to mock review.
    """
    if client:
        prompt = f"""
Review this code file: {file_name}.
Provide feedback on readability, performance, security, and bugs.
Code:
{code}
"""
        try:
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.5
            )
            return response.choices[0].message.content
        except OpenAIError as e:
            # Fallback to mock feedback
            return (
                f"⚠️ AI feedback could not be generated: {e}\n"
                "- Check code readability\n"
                "- Consider performance improvements\n"
                "- Ensure security best practices\n"
                "- Look for possible bugs"
            )
    else:
        # No API key or OpenAI unavailable
        return (
            f"⚠️ AI feedback disabled for {file_name}.\n"
            "- Check code readability\n"
            "- Consider performance improvements\n"
            "- Ensure security best practices\n"
            "- Look for possible bugs"
        )

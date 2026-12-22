from dotenv import load_dotenv
from google import genai
from google.genai import types
from safe_sandbox_poc.sandbox_tool import run_python_in_sandbox


load_dotenv()

_client = genai.Client()
MODEL_ID = "gemini-3.5-flash-lite"

client = genai.Client(http_options={"api_version": "v1beta"})


def execute_python_code(python_code: str) -> str:
    """
    Python code ko ek safe, isolated Cloud Sandbox (E2B) mein run karta hai.
    Kisi bhi math, finance calculation, ya data processing ke liye is tool ka use karo.
    Hamesha final result ko `print()` karo.
    """
    result = run_python_in_sandbox(python_code)
    if not result.success:
        return f"Execution Failed ({result.duration_ms}ms): {result.error}"
    return f"Output ({result.duration_ms}ms):\n{result.stdout or '(no output)'}"


def ask_code_agent(user_query: str) -> str:
    """Gemini 2.5 Flash ko sandbox tool ke saath run karta hai."""
    response = _client.models.generate_content(
        model=MODEL_ID,
        contents=user_query,
        config=types.GenerateContentConfig(
            system_instruction=(
                "Tum ek smart Indian Finance & Python AI Assistant ho. "
                "Calculations kabhi andaze se mat karo — hamesha `execute_python_code` tool se "
                "Python code run karke exact answer verify karo. Jawab crisp aur clear rakho."
            ),
            tools=[execute_python_code],
            temperature=0.0,
        ),
    )
    return (response.text or "").strip()
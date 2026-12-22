import time
from dotenv import load_dotenv
from e2b_code_interpreter import Sandbox
from safe_sandbox_poc.schemas import CodeExecutionResult

# .env se E2B_API_KEY automatic load ho jayegi
load_dotenv()


def run_python_in_sandbox(code: str) -> CodeExecutionResult:
    """
    AI ke likhe Python code ko ek fresh, isolated E2B Cloud MicroVM mein chalata hai.
    Execution khatam hote hi sandbox automatically destroy ho jata hai.
    """
    start = time.perf_counter()

    # Fresh disposable Linux MicroVM (60s hard timeout guardrail)
    with Sandbox.create(timeout=60) as sandbox:
        execution = sandbox.run_code(code)

    duration_ms = round((time.perf_counter() - start) * 1000, 1)

    stdout_text = "\n".join(execution.logs.stdout).strip()
    stderr_text = "\n".join(execution.logs.stderr).strip()

    # Agar last line mein print() ke bina value thi (Jupyter style), use bhi capture karo
    if not stdout_text and execution.text:
        stdout_text = execution.text.strip()

    error_text = None
    if execution.error:
        error_text = f"{execution.error.name}: {execution.error.value}"

    return CodeExecutionResult(
        success=execution.error is None,
        stdout=stdout_text,
        stderr=stderr_text,
        error=error_text,
        duration_ms=duration_ms,
    )

# uv run python -c "from safe_sandbox_poc.sandbox_tool import run_python_in_sandbox; print(run_python_in_sandbox('import os; print(\"KEY:\", os.getenv(\"GEMINI_API_KEY\"))'))" 
# output success=True stdout='KEY: None' stderr='' error=None duration_ms=1708.2


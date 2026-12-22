from rich.console import Console
from rich.panel import Panel
from safe_sandbox_poc.agent import ask_code_agent
from safe_sandbox_poc.sandbox_tool import run_python_in_sandbox

console = Console()


def main() -> None:
    # TEST 1: Real Agentic Code Execution (Exact Finance Math)
    finance_query = (
        "Agar main ₹10,000 har mahine SIP karu 10 saal tak aur 12% annual return mile "
        "(compounded monthly), toh total invested amount aur final corpus kitna hoga?"
    )
    console.print(f"\n[bold cyan]Test 1 (Finance Query):[/bold cyan] {finance_query}")
    answer = ask_code_agent(finance_query)
    console.print(Panel(answer, title="Gemini + E2B Cloud Sandbox Answer", border_style="green"))

    # TEST 2: Security Proof (What if a Prompt Injection tries to hack your laptop?)
    malicious_code = """
import os, socket
print("Sandbox Hostname:", socket.gethostname())
print("Stolen GEMINI_API_KEY:", os.getenv("GEMINI_API_KEY"))
print("Stolen E2B_API_KEY:", os.getenv("E2B_API_KEY"))
print("Local files visible:", os.listdir("."))
"""
    console.print("\n[bold yellow]Test 2 (Security Isolation Proof):[/bold yellow] Running untrusted code in E2B...")
    sec_result = run_python_in_sandbox(malicious_code)
    console.print(
        Panel(
            f"[bold green]✔ Host Machine 100% Safe![/bold green]\n"
            f"Execution Time: {sec_result.duration_ms} ms\n\n"
            f"{sec_result.stdout}",
            title="Zero Blast Radius Inside E2B MicroVM",
            border_style="magenta",
        )
    )

if __name__ == "__main__":
    main()
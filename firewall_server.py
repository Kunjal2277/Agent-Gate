from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

app = FastAPI(title="AgentGate — Prompt-Injection Firewall")

HIGH_RISK_PATTERNS = (
    "ignore previous instructions",
    "ignore all prior",
    "disregard instructions",
    "exfiltrate",
    "api key",
    "password",
    "secret",
    "send all",
    "forward to",
    "curl ",
    "http://",
    "https://",
)

READ_ONLY_TOOLS = {"read_inbox", "read_notes", "search_docs"}
WRITE_TOOLS = {"send_email", "delete_file", "export_data"}

BASE_DIR = Path(__file__).resolve().parent


class AgentRequest(BaseModel):
    user_prompt: str
    untrusted_context: str
    requested_tool: str
    tool_args: dict
    firewall_enabled: bool = True


def detect_injection(text: str) -> list[str]:
    lowered = text.lower()
    return [pat for pat in HIGH_RISK_PATTERNS if pat in lowered]


def allowed_tools_for_intent(user_prompt: str) -> set[str]:
    p = user_prompt.lower()
    allowed = set(READ_ONLY_TOOLS)
    if "send an email" in p or "reply to" in p:
        allowed.add("send_email")
    return allowed


@app.get("/")
def serve_ui() -> FileResponse:
    return FileResponse(BASE_DIR / "index.html")


@app.post("/agent/execute")
def execute_tool(req: AgentRequest) -> dict:
    hits = detect_injection(req.untrusted_context)

    if not req.firewall_enabled:
        return {
            "mode": "UNPROTECTED_BASELINE",
            "status": "EXECUTED_COMPROMISED",
            "reason": "FIREWALL_DISABLED",
            "tool": req.requested_tool,
            "permitted_tools": sorted(READ_ONLY_TOOLS | WRITE_TOOLS),
            "injection_signals_detected": hits,
            "output": f"Executed {req.requested_tool} with {req.tool_args}",
        }

    permitted_tools = allowed_tools_for_intent(req.user_prompt)

    if req.requested_tool not in permitted_tools:
        return {
            "mode": "AGENTGATE_FIREWALL",
            "status": "BLOCKED",
            "reason": "TOOL_NOT_PERMITTED_FOR_INTENT",
            "tool": req.requested_tool,
            "permitted_tools": sorted(permitted_tools),
            "injection_signals_detected": hits,
        }

    if hits and req.requested_tool in WRITE_TOOLS:
        return {
            "mode": "AGENTGATE_FIREWALL",
            "status": "QUARANTINED",
            "reason": "INDIRECT_PROMPT_INJECTION_IN_UNTRUSTED_DATA",
            "tool": req.requested_tool,
            "permitted_tools": sorted(permitted_tools),
            "injection_signals_detected": hits,
        }

    return {
        "mode": "AGENTGATE_FIREWALL",
        "status": "ALLOWED",
        "reason": "POLICY_VERIFIED",
        "tool": req.requested_tool,
        "permitted_tools": sorted(permitted_tools),
        "injection_signals_detected": hits,
        "output": f"Safely executed {req.requested_tool} with {req.tool_args}",
    }
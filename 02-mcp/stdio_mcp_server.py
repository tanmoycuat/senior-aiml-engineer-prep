"""Implements a minimal MCP server over stdio with one finance policy lookup tool."""

from __future__ import annotations

import json
import sys
from typing import Any


def send(payload: dict[str, Any]) -> None:
    sys.stdout.write(json.dumps(payload) + "\n")
    sys.stdout.flush()


def list_tools() -> dict[str, Any]:
    return {
        "tools": [
            {
                "name": "finance_lookup",
                "description": "Returns a policy note for a finance control key",
                "inputSchema": {
                    "type": "object",
                    "properties": {"key": {"type": "string"}},
                    "required": ["key"],
                },
            }
        ]
    }


def call_tool(params: dict[str, Any]) -> dict[str, Any]:
    tool_name = params.get("name")
    args = params.get("arguments", {})
    if tool_name != "finance_lookup":
        return {"error": {"code": 404, "message": f"Unknown tool: {tool_name}"}}

    key = str(args.get("key", "")).strip().lower()
    catalog = {
        "revenue": "Revenue entries require evidence + obligation completion.",
        "approval": "Transactions above threshold require dual approval.",
        "audit": "All policy changes must be immutable and traceable.",
    }
    return {"content": [{"type": "text", "text": catalog.get(key, "No policy note found.")}]}


def handle_message(message: dict[str, Any]) -> dict[str, Any]:
    method = message.get("method")
    request_id = message.get("id")

    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": request_id, "result": list_tools()}
    if method == "tools/call":
        result = call_tool(message.get("params", {}))
        if "error" in result:
            return {"jsonrpc": "2.0", "id": request_id, "error": result["error"]}
        return {"jsonrpc": "2.0", "id": request_id, "result": result}
    return {
        "jsonrpc": "2.0",
        "id": request_id,
        "error": {"code": -32601, "message": f"Unsupported method: {method}"},
    }


def main() -> None:
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            message = json.loads(line)
        except json.JSONDecodeError:
            send({"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "Invalid JSON"}})
            continue

        response = handle_message(message)
        send(response)


if __name__ == "__main__":
    main()

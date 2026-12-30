"""Exposes a minimal MCP-compatible HTTP endpoint with API-key checking and one lookup tool."""

from __future__ import annotations

import os
from typing import Any

from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel, Field


class MCPRequest(BaseModel):
    method: str
    params: dict[str, Any] = Field(default_factory=dict)
    id: int | str | None = None


app = FastAPI(title="MCP HTTP Example", version="1.0.0")


def check_api_key(authorization: str | None) -> None:
    expected = os.getenv("MCP_API_KEY", "").strip()
    if not expected:
        return
    if authorization != f"Bearer {expected}":
        raise HTTPException(status_code=401, detail="Unauthorized")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/mcp")
def mcp_endpoint(payload: MCPRequest, authorization: str | None = Header(default=None)) -> dict[str, Any]:
    check_api_key(authorization)

    if payload.method == "tools/list":
        return {
            "jsonrpc": "2.0",
            "id": payload.id,
            "result": {
                "tools": [
                    {
                        "name": "risk_flag_lookup",
                        "description": "Fetches a risk note for an entity id",
                        "inputSchema": {
                            "type": "object",
                            "properties": {"entityId": {"type": "string"}},
                            "required": ["entityId"],
                        },
                    }
                ]
            },
        }

    if payload.method == "tools/call":
        tool_name = payload.params.get("name")
        args = payload.params.get("arguments", {})
        if tool_name != "risk_flag_lookup":
            return {
                "jsonrpc": "2.0",
                "id": payload.id,
                "error": {"code": 404, "message": f"Unknown tool: {tool_name}"},
            }
        entity_id = str(args.get("entityId", "")).strip()
        note = f"Entity {entity_id} has no active escalations."
        return {
            "jsonrpc": "2.0",
            "id": payload.id,
            "result": {"content": [{"type": "text", "text": note}]},
        }

    return {
        "jsonrpc": "2.0",
        "id": payload.id,
        "error": {"code": -32601, "message": f"Unsupported method: {payload.method}"},
    }

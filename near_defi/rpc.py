from __future__ import annotations

import asyncio
import base64
import json
import urllib.request
from dataclasses import dataclass
from typing import Any


class JsonRpcError(RuntimeError):
    def __init__(self, payload: dict[str, Any]):
        super().__init__(json.dumps(payload, sort_keys=True))
        self.payload = payload


@dataclass(slots=True)
class NearRpcClient:
    endpoint: str = "https://rpc.mainnet.near.org"
    timeout: float = 20.0

    async def call(self, method: str, params: dict[str, Any]) -> Any:
        return await asyncio.to_thread(self.call_sync, method, params)

    def call_sync(self, method: str, params: dict[str, Any]) -> Any:
        body = json.dumps({"jsonrpc": "2.0", "id": "near-defi", "method": method, "params": params}).encode()
        req = urllib.request.Request(self.endpoint, data=body, headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=self.timeout) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
        if "error" in payload:
            raise JsonRpcError(payload["error"])
        return payload.get("result")

    async def view_account(self, account_id: str) -> dict[str, Any]:
        return await self.call("query", {"request_type": "view_account", "finality": "final", "account_id": account_id})

    async def call_view_function(self, contract_id: str, method_name: str, args: dict[str, Any] | None = None) -> Any:
        encoded_args = base64.b64encode(json.dumps(args or {}).encode()).decode()
        result = await self.call("query", {
            "request_type": "call_function",
            "finality": "optimistic",
            "account_id": contract_id,
            "method_name": method_name,
            "args_base64": encoded_args,
        })
        raw = bytes(result.get("result", []))
        if not raw:
            return None
        return json.loads(raw.decode("utf-8"))

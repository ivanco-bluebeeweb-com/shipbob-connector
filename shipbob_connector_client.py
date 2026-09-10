"""HTTP client for ShipBob API."""
from __future__ import annotations
import httpx
from typing import Any, Optional

DEFAULT_BASE = "https://api.shipbob.com/2.0"

class ShipBobClient:
    def __init__(self, api_key: str, base_url: str = ""):
        self.api_key = api_key.strip()
        self.base_url = (base_url.strip() if base_url else DEFAULT_BASE).rstrip("/")
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "User-Agent": "Imperal-ShipBob-Connector/1.0.0"
        }
        self.timeout = httpx.Timeout(30.0, connect=10.0)

    async def verify_auth(self) -> dict[str, Any]:
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            try:
                resp = await client.get(f"{self.base_url}/channel", headers=self.headers)
                if resp.status_code in (200, 201, 204):
                    return {"status": "ok", "data": resp.json() if resp.content else {}}
                return {"status": "error", "error": f"HTTP {resp.status_code}: {resp.text}"}
            except Exception as e:
                return {"status": "error", "error": str(e)}

    async def list_shipments(self, limit: int = 20) -> list[dict[str, Any]]:
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            resp = await client.get(f"{self.base_url}/order", headers=self.headers, params={"limit": limit})
            if resp.status_code == 200:
                data = resp.json()
                orders = []
                if isinstance(data, list):
                    orders = data
                elif isinstance(data, dict):
                    for k in ["data", "orders", "items", "results"]:
                        if k in data and isinstance(data[k], list):
                            orders = data[k]
                            break
                shipments = []
                for o in orders:
                    s_list = o.get("shipments") or []
                    if isinstance(s_list, list):
                        for s in s_list:
                            if isinstance(s, dict):
                                s["order_id"] = o.get("id")
                                shipments.append(s)
                return shipments[:limit] if shipments else orders[:limit]
            return []

    async def get_shipment(self, shipment_id: str) -> dict[str, Any]:
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            resp = await client.get(f"{self.base_url}/shipment/{shipment_id}", headers=self.headers)
            if resp.status_code == 200:
                return resp.json() if resp.content else {}
            # Fallback to order check if shipmentId is an orderId
            r_ord = await client.get(f"{self.base_url}/order/{shipment_id}", headers=self.headers)
            if r_ord.status_code == 200:
                return r_ord.json() if r_ord.content else {}
            return {}

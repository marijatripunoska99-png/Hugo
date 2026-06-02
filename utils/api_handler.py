#!/usr/bin/env python3
import requests, logging
from typing import Optional, Dict, Any

logger = logging.getLogger(__name__)

class APIHandler:
    @staticmethod
    def make_request(url: str, method: str = 'GET', headers: Optional[Dict] = None, data: Optional[Dict] = None, timeout: int = 30) -> Dict[str, Any]:
        try:
            if method == 'GET':
                response = requests.get(url, headers=headers, timeout=timeout)
            elif method == 'POST':
                response = requests.post(url, headers=headers, json=data, timeout=timeout)
            else:
                raise ValueError(f"Unsupported: {method}")
            response.raise_for_status()
            return response.json()
        except Exception as e:
            logger.error(f"API error: {e}")
            return {"error": str(e)}
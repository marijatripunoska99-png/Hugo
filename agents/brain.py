#!/usr/bin/env python3
import os, json, logging
from typing import Optional, Dict, List, Any
from datetime import datetime

logger = logging.getLogger(__name__)

class HugoBrain:
    def __init__(self):
        self.language = os.getenv('DEFAULT_LANGUAGE', 'mk')
        self.model = os.getenv('OPENAI_MODEL', 'gpt-4')
        self.memory = {}
        self.ai_type = self._detect_ai_model()
        logger.info(f"✅ Hugo Brain initialized with {self.ai_type}")
    
    def _detect_ai_model(self) -> str:
        if os.getenv('OPENAI_API_KEY'):
            return 'openai'
        elif os.getenv('OLLAMA_ENABLED', 'false').lower() == 'true':
            return 'ollama'
        elif os.getenv('HUGGINGFACE_API_KEY'):
            return 'huggingface'
        else:
            return 'local'
    
    def process_query(self, query: str, language: Optional[str] = None) -> str:
        if language:
            self.language = language
        try:
            self._store_memory(query)
            if self.language == 'mk':
                return f"✅ Примена на запрос: {query}"
            else:
                return f"✅ Query received: {query}"
        except Exception as e:
            logger.error(f"Error: {e}")
            return f"Error: {str(e)}"
    
    def _store_memory(self, query: str):
        timestamp = datetime.now().isoformat()
        self.memory[timestamp] = {'query': query, 'language': self.language}
    
    def get_memory(self, limit: int = 10) -> List[Dict]:
        items = list(self.memory.items())
        return items[-limit:]
    
    def clear_memory(self):
        self.memory = {}
        logger.info("Memory cleared")
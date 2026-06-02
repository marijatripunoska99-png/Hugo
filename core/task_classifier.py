#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Task Classifier - Detects task types automatically
"""

import logging
from typing import Tuple

logger = logging.getLogger(__name__)

class TaskClassifier:
    """Classify tasks into categories"""
    
    def __init__(self):
        self.categories = {
            'social': ['social', 'instagram', 'tiktok', 'twitter', 'facebook', 'youtube', 'post', 'engagement'],
            'crypto': ['crypto', 'bitcoin', 'ethereum', 'blockchain', 'nft', 'defi', 'token', 'coin'],
            'fraud': ['scam', 'fraud', 'fake', 'phishing', 'malicious', 'suspicious', 'montage'],
            'technical': ['code', 'python', 'javascript', 'api', 'database', 'server', 'debug', 'optimize'],
            'content': ['video', 'montage', 'edit', 'quality', 'seo', 'thumbnail', 'description'],
            'marketing': ['marketing', 'campaign', 'conversion', 'roi', 'analytics', 'a/b test', 'seo']
        }
    
    def classify(self, task: str) -> Tuple[str, float]:
        """Classify task and return type with confidence"""
        task_lower = task.lower()
        scores = {}
        
        # Score each category
        for category, keywords in self.categories.items():
            score = 0
            for keyword in keywords:
                if keyword in task_lower:
                    score += 1
            scores[category] = score
        
        # Get best match
        if max(scores.values()) == 0:
            return 'unknown', 0.5
        
        best_category = max(scores, key=scores.get)
        confidence = min(scores[best_category] / len(self.categories[best_category]), 1.0)
        
        logger.info(f"Task classified as: {best_category} ({confidence:.1%})")
        return best_category, confidence

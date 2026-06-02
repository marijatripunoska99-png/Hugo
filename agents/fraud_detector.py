#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Fraud Detector - Detects scams and suspicious content
"""

import logging

logger = logging.getLogger(__name__)

class FraudDetector:
    """Fraud and scam detection agent"""
    
    def __init__(self):
        self.name = 'FraudDetector'
        self.suspicious_patterns = [
            'guaranteed returns',
            'too good to be true',
            'limited time offer',
            'act now',
            'make money fast'
        ]
    
    def detect_fraud(self, content: str) -> dict:
        """Detect fraud in content"""
        content_lower = content.lower()
        
        red_flags = sum(1 for pattern in self.suspicious_patterns 
                       if pattern in content_lower)
        
        fraud_score = min(red_flags / len(self.suspicious_patterns), 1.0)
        
        return {
            'type': 'fraud_detection',
            'fraud_score': fraud_score,
            'risk_level': 'HIGH' if fraud_score > 0.6 else 'LOW',
            'red_flags': red_flags,
            'verdict': 'LIKELY SCAM' if fraud_score > 0.6 else 'LEGITIMATE',
            'reasoning': [
                'Suspicious language patterns detected',
                'Classic scam indicators present'
            ]
        }

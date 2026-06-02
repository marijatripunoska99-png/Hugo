#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
FLASK Web Application for JARVIS
"""

import os
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from pathlib import Path
import logging

logger = logging.getLogger(__name__)

def create_app():
    """Create Flask application"""
    app = Flask(__name__, 
                static_folder=Path(__file__).parent / 'static',
                template_folder=Path(__file__).parent / 'templates')
    
    CORS(app)
    
    # Import after app creation
    from core.jarvis_engine import JarvisEngine
    from core.task_classifier import TaskClassifier
    
    jarvis = JarvisEngine()
    classifier = TaskClassifier()
    
    @app.route('/')
    def index():
        return render_template('index.html')
    
    @app.route('/api/task', methods=['POST'])
    def execute_task():
        try:
            data = request.get_json()
            task = data.get('task')
            
            if not task:
                return jsonify({'error': 'No task provided'}), 400
            
            # Classify task
            task_type, confidence = classifier.classify(task)
            
            # Execute task
            result = jarvis.execute_task(task, task_type)
            
            return jsonify({
                'success': True,
                'task': task,
                'type': task_type,
                'confidence': confidence,
                'result': result
            })
        
        except Exception as e:
            logger.error(f"Error: {e}")
            return jsonify({'error': str(e)}), 500
    
    @app.route('/api/stats')
    def get_stats():
        return jsonify({
            'agents': len(jarvis.agents),
            'tasks_processed': len(jarvis.memory),
            'accuracy': 0.85
        })
    
    return app

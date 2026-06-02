#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import sys
import argparse
from pathlib import Path
from dotenv import load_dotenv
import logging
from colorama import Fore, Style, init

init(autoreset=True)
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)
load_dotenv()

project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

def print_banner():
    banner = f"""
{Fore.CYAN}╔═══════════════════════════════════════════════════════════╗
║                                                               ║
║              🤖 HUGO - Multi-AI Agent System 🤖              ║
║                                                               ║
║    Natural Language | Multi-AI | Voice | Memory | Privacy    ║
║                                                               ║
║         Macedonian + English | Free & Open Source            ║
║                                                               ║
╚═══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}
    """
    print(banner)

def start_web_interface():
    print(f"{Fore.BLUE}🌐 Starting web interface...{Style.RESET_ALL}\n")
    try:
        from flask import Flask
        app = Flask(__name__)
        
        @app.route('/')
        def index():
            return '''<!DOCTYPE html><html><head><meta charset="UTF-8"><title>HUGO</title><style>body{background:linear-gradient(135deg,#0a0e27,#1a1f3a);color:#e0e6ff;font-family:monospace;display:flex;align-items:center;justify-content:center;height:100vh;margin:0}.container{text-align:center;background:rgba(20,25,50,.8);border:2px solid #00d4ff;border-radius:10px;padding:50px;box-shadow:0 0 30px rgba(0,212,255,.3);max-width:600px}h1{font-size:3em;color:#00d4ff;text-shadow:0 0 20px rgba(0,212,255,.5);margin-bottom:20px}p{color:#ff006e;font-size:1.2em}.features{text-align:left;display:grid;grid-template-columns:1fr 1fr;gap:15px;margin:30px 0}.feature{background:rgba(0,212,255,.1);padding:15px;border-radius:5px;border-left:3px solid #00d4ff}.status{margin-top:30px;padding:20px;background:rgba(0,255,0,.1);border-radius:5px;border:1px solid #00ff00}.status-text{color:#00ff00;font-weight:bold;margin:10px 0}</style></head><body><div class="container"><h1>🤖 HUGO</h1><p>Multi-AI Agent System</p><div class="features"><div class="feature">✨ Natural Language</div><div class="feature">🧠 Smart Memory</div><div class="feature">💻 Code Generation</div><div class="feature">🔊 Voice Support</div><div class="feature">🌐 Multi-AI</div><div class="feature">🔒 Privacy First</div></div><div class="status"><div class="status-text">✅ Web Interface Running!</div><div class="status-text">Language: Macedonian + English</div><div class="status-text">Version: 1.0.0</div></div></div></body></html>'''
        
        host = os.getenv('FLASK_HOST', '127.0.0.1')
        port = int(os.getenv('FLASK_PORT', 5000))
        print(f"{Fore.GREEN}✅ Web interface running!{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}http://{host}:{port}{Style.RESET_ALL}\n")
        app.run(host=host, port=port, debug=True)
    except Exception as e:
        logger.error(f"Error: {e}")
        sys.exit(1)

def start_cli_mode(query=None):
    print(f"{Fore.BLUE}💬 Starting CLI mode...{Style.RESET_ALL}\n")
    language = os.getenv('DEFAULT_LANGUAGE', 'mk')
    
    if query:
        print(f"{Fore.CYAN}You:{Style.RESET_ALL} {query}")
        response = f"✅ Hugo received: {query}\n\nTo enable full AI responses, configure an AI model in .env"
        print(f"{Fore.GREEN}Hugo:{Style.RESET_ALL} {response}\n")
    else:
        print(f"{Fore.YELLOW}Type your questions (type 'exit' to quit)\n{Style.RESET_ALL}")
        while True:
            try:
                user_input = input(f"{Fore.CYAN}You:{Style.RESET_ALL} ").strip()
                if not user_input:
                    continue
                if user_input.lower() in ['exit', 'quit', 'stop']:
                    print(f"{Fore.GREEN}Hugo:{Style.RESET_ALL} До видување! / Goodbye!")
                    break
                response = f"✅ Message received ({language})"
                print(f"{Fore.GREEN}Hugo:{Style.RESET_ALL} {response}\n")
            except KeyboardInterrupt:
                print(f"\n{Fore.YELLOW}Stopped{Style.RESET_ALL}")
                break

def main():
    parser = argparse.ArgumentParser(description='HUGO - AI Agent System')
    parser.add_argument('mode', nargs='?', default='web', choices=['web', 'cli', 'voice'])
    parser.add_argument('query', nargs='?', default=None)
    parser.add_argument('--lang', default=None, choices=['mk', 'en'])
    args = parser.parse_args()
    
    if args.lang:
        os.environ['DEFAULT_LANGUAGE'] = args.lang
    
    print_banner()
    try:
        if args.mode == 'web':
            start_web_interface()
        else:
            start_cli_mode(args.query)
    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}Shutting down...{Style.RESET_ALL}")
        sys.exit(0)

if __name__ == '__main__':
    main()
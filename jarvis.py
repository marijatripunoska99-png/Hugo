#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
JARVIS - Complete AI Assistant System
Multi-Agent, Self-Learning, Task-Oriented
Version: 1.0.0
"""

import os
import sys
import argparse
import logging
from pathlib import Path
from dotenv import load_dotenv
from colorama import Fore, Style, init

init(autoreset=True)

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Load environment
load_dotenv()

# Add to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from core.jarvis_engine import JarvisEngine
from core.task_classifier import TaskClassifier
from web.flask_app import create_app

def print_banner():
    banner = f"""
{Fore.CYAN}
    ██╗ █████╗ ██████╗ ██╗   ██╗██╗███████╗
    ██║██╔══██╗██╔══██╗██║   ██║██║██╔════╝
    ██║███████║██████╔╝██║   ██║██║███████╗
    ██║██╔══██║██╔══██╗╚██╗ ██╔╝██║╚════██║
    ██║██║  ██║██║  ██║ ╚████╔╝ ██║███████║
    ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝  ╚═══╝  ╚═╝╚══════╝

    Your Personal AI Assistant
    Multi-Agent | Self-Learning | Task-Oriented
{Style.RESET_ALL}
    """
    print(banner)

def start_web_interface():
    print(f"{Fore.BLUE}🌐 Starting JARVIS Web Interface...{Style.RESET_ALL}\n")
    app = create_app()
    host = os.getenv('FLASK_HOST', '127.0.0.1')
    port = int(os.getenv('FLASK_PORT', 5000))
    print(f"{Fore.GREEN}✅ JARVIS running at http://{host}:{port}{Style.RESET_ALL}\n")
    app.run(host=host, port=port, debug=True)

def start_cli_mode(task=None):
    print(f"{Fore.BLUE}💬 Starting JARVIS CLI Mode...{Style.RESET_ALL}\n")
    
    jarvis = JarvisEngine()
    classifier = TaskClassifier()
    
    if task:
        print(f"{Fore.CYAN}Task:{Style.RESET_ALL} {task}\n")
        
        # Classify task
        task_type, confidence = classifier.classify(task)
        print(f"{Fore.YELLOW}🔍 Task Type: {task_type} ({confidence:.1%} confidence){Style.RESET_ALL}\n")
        
        # Execute task
        result = jarvis.execute_task(task, task_type)
        print(f"{Fore.GREEN}✅ Result:{Style.RESET_ALL}")
        print(result)
    else:
        print(f"{Fore.YELLOW}Enter your commands (type 'exit' to quit)\n{Style.RESET_ALL}")
        
        while True:
            try:
                task = input(f"{Fore.CYAN}JARVIS>{Style.RESET_ALL} ").strip()
                
                if not task:
                    continue
                
                if task.lower() in ['exit', 'quit', 'stop']:
                    print(f"{Fore.GREEN}Goodbye!{Style.RESET_ALL}")
                    break
                
                # Classify and execute
                task_type, confidence = classifier.classify(task)
                print(f"{Fore.YELLOW}🔍 Task Type: {task_type} ({confidence:.1%})\n{Style.RESET_ALL}")
                
                result = jarvis.execute_task(task, task_type)
                print(f"{Fore.GREEN}{result}\n{Style.RESET_ALL}")
            
            except KeyboardInterrupt:
                print(f"\n{Fore.YELLOW}Interrupted{Style.RESET_ALL}")
                break
            except Exception as e:
                print(f"{Fore.RED}Error: {e}{Style.RESET_ALL}\n")

def main():
    parser = argparse.ArgumentParser(description='JARVIS - AI Assistant System')
    parser.add_argument('task', nargs='?', default=None, help='Task to execute')
    parser.add_argument('--mode', choices=['web', 'cli'], default='web')
    parser.add_argument('--agent', help='Specific agent to use')
    parser.add_argument('--learn', action='store_true', help='Enable learning mode')
    parser.add_argument('--upgrade', action='store_true', help='Upgrade skills')
    parser.add_argument('--stats', action='store_true', help='Show statistics')
    
    args = parser.parse_args()
    
    print_banner()
    
    if args.upgrade:
        print(f"{Fore.BLUE}📈 Upgrading skills...{Style.RESET_ALL}\n")
        jarvis = JarvisEngine()
        jarvis.upgrade_skills()
        print(f"{Fore.GREEN}✅ Skills upgraded!{Style.RESET_ALL}\n")
    elif args.stats:
        print(f"{Fore.BLUE}📊 JARVIS Statistics{Style.RESET_ALL}\n")
        jarvis = JarvisEngine()
        print(jarvis.get_stats())
    elif args.mode == 'web' or (not args.task and not args.learn):
        start_web_interface()
    else:
        start_cli_mode(args.task)

if __name__ == '__main__':
    main()

#!/usr/bin/env python3
from agents.brain import HugoBrain

def example_1():
    print("=== Example 1: Basic Query ===")
    brain = HugoBrain()
    response = brain.process_query("Помогни ми со Python", language='mk')
    print(f"Response: {response}\n")

def example_2():
    print("=== Example 2: Memory ===")
    brain = HugoBrain()
    queries = ["Query 1", "Query 2", "Query 3"]
    for q in queries:
        brain.process_query(q, language='mk')
    memory = brain.get_memory(limit=3)
    print(f"Stored: {len(memory)} items\n")

if __name__ == '__main__':
    example_1()
    example_2()
    print("✅ Examples complete!")
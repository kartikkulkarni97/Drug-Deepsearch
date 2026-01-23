"""
Quick test to verify everything works
"""
import asyncio
import sys
from main import run_research, RESEARCH_PROGRESS
from agent import graph

async def test():
    research_id = "test-123"
    topic = "Olaparib"
    thread_config = {
        "configurable": {
            "thread_id": research_id,
            "planner_provider": "openai",
            "planner_model": "gpt-4o",
            "writer_provider": "openai",
            "writer_model": "gpt-4o",
            "report_structure": "Test structure",
            "max_search_depth": 1,
            "number_of_queries": 2,
            "user_instructions": "Test instructions"
        }
    }
    
    print("Starting test research...")
    await run_research(research_id, topic, thread_config, None)
    print(f"\nProgress: {RESEARCH_PROGRESS.get(research_id, {})}")

if __name__ == "__main__":
    asyncio.run(test())


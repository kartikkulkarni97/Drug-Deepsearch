"""
Simple test script for API endpoints
Run this to test if API is working: python test_api.py
"""

import requests
import json

BASE_URL = "http://localhost:8009"

def test_start_research():
    """Test the start_research endpoint"""
    url = f"{BASE_URL}/api/start_research"
    data = {
        "topic": "Dostarlimab"
    }
    
    print(f"Testing: POST {url}")
    print(f"Data: {json.dumps(data, indent=2)}")
    
    try:
        response = requests.post(url, json=data)
        print(f"\nStatus Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        
        if response.status_code == 200:
            research_id = response.json().get("research_id")
            print(f"\n✓ SUCCESS! Research ID: {research_id}")
            print(f"\nTo check progress, use:")
            print(f"GET {BASE_URL}/api/progress/{research_id}")
            return research_id
        else:
            print(f"\n✗ ERROR: {response.text}")
            return None
    except Exception as e:
        print(f"\n✗ EXCEPTION: {e}")
        return None

def test_progress(research_id):
    """Test the progress endpoint"""
    if not research_id:
        return
    
    url = f"{BASE_URL}/api/progress/{research_id}"
    print(f"\n\nTesting: GET {url}")
    
    try:
        response = requests.get(url)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except Exception as e:
        print(f"✗ EXCEPTION: {e}")

if __name__ == "__main__":
    print("=" * 60)
    print("API TEST SCRIPT")
    print("=" * 60)
    print(f"\nMake sure the server is running on {BASE_URL}")
    print("Start server with: uvicorn main:app --reload\n")
    
    research_id = test_start_research()
    
    if research_id:
        import time
        print("\nWaiting 3 seconds before checking progress...")
        time.sleep(3)
        test_progress(research_id)


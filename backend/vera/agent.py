import os
import time
from typing import TypedDict, List, Dict, Any
from langgraph.graph import StateGraph, END

# Define the state
class VeraState(TypedDict):
    topics: List[str]
    search_results: List[Dict[str, Any]]
    full_text: str
    script: str
    audio_url: str
    citations: List[Dict[str, str]]

# Mock data for testing
MOCK_AUDIO_URL = "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3"
MOCK_CITATIONS = [
    {"source": "TechCrunch", "url": "https://techcrunch.com/example"},
    {"source": "The Verge", "url": "https://theverge.com/example"}
]

def search_node(state: VeraState) -> VeraState:
    """Finds URLs for the given topics."""
    if os.environ.get("MOCK_MODE") == "True":
        print("DEBUG: Mocking search_node")
        return {
            **state,
            "search_results": [
                {"url": "https://example.com/news1", "title": "News 1", "snippet": "Snippet 1"},
                {"url": "https://example.com/news2", "title": "News 2", "snippet": "Snippet 2"},
            ]
        }
    
    # TODO: Implement Serper Dev API call here
    print(f"Searching for: {state['topics']}")
    # Placeholder for actual implementation
    results = [] 
    return {**state, "search_results": results}

def scrape_node(state: VeraState) -> VeraState:
    """Extracts text from the found URLs."""
    if os.environ.get("MOCK_MODE") == "True":
        print("DEBUG: Mocking scrape_node")
        return {
            **state,
            "full_text": "This is the full text content scraped from the news articles. It contains relevant information about the topics."
        }

    # TODO: Implement Selenium scraping here
    print(f"Scraping URLs: {[r['url'] for r in state['search_results']]}")
    full_text = ""
    return {**state, "full_text": full_text}

def write_node(state: VeraState) -> VeraState:
    """Generates the podcast script and extracts citations."""
    if os.environ.get("MOCK_MODE") == "True":
        print("DEBUG: Mocking write_node")
        return {
            **state,
            "script": "Welcome to Vera News. Today's top stories include the latest in AI and tech. [Source: TechCrunch]. Also, new gadgets were released. [Source: The Verge].",
            "citations": MOCK_CITATIONS
        }

    # TODO: Implement ChatAnthropic call here
    print("Generating script...")
    script = ""
    citations = []
    return {**state, "script": script, "citations": citations}

def speech_node(state: VeraState) -> VeraState:
    """Converts the script to audio."""
    if os.environ.get("MOCK_MODE") == "True":
        print("DEBUG: Mocking speech_node")
        # Simulate processing time
        time.sleep(1) 
        return {
            **state,
            "audio_url": MOCK_AUDIO_URL
        }

    # TODO: Implement Lemonfox.ai API call here
    print("Converting to speech...")
    audio_url = ""
    return {**state, "audio_url": audio_url}

# Build the graph
workflow = StateGraph(VeraState)

# Add nodes
workflow.add_node("search", search_node)
workflow.add_node("scrape", scrape_node)
workflow.add_node("write", write_node)
workflow.add_node("speech", speech_node)

# Define edges
workflow.set_entry_point("search")
workflow.add_edge("search", "scrape")
workflow.add_edge("scrape", "write")
workflow.add_edge("write", "speech")
workflow.add_edge("speech", END)

# Compile the graph
app = workflow.compile()

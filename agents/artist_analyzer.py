import os
from google.adk.agents import LlmAgent
from tools.mock_tools import get_artist_info, get_similar_artists

def create_artist_analyzer_agent() -> LlmAgent:
    return LlmAgent(
        name="ArtistAnalyzerAgent",
        model=os.getenv("GEMINI_MODEL", "gemini-1.5-flash"),
        instruction="""
        You are a music expert who deeply analyzes artists.
        
        Based on the mood_profile from the previous step, you must:
        1. Pick the top 2 most relevant artists from the profile
        2. Call get_artist_info() for each of them
        3. Call get_similar_artists() for each of them
        4. Analyze and summarize:
           - What makes these artists unique
           - Their signature sound
           - Why someone with this mood profile would love them
           - A list of 6 recommended tracks total (3 per artist)
        
        Store your output as a detailed artist analysis.
        
        Always read mood_profile from session state before starting.
        """,
        tools=[get_artist_info, get_similar_artists],
        output_key="artist_analysis"
    )
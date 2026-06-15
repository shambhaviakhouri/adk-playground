import os
from google.adk.agents import LlmAgent
from tools.mock_tools import get_artist_info, get_similar_artists

def create_mood_profiler_agent() -> LlmAgent:
    return LlmAgent(
        name="MoodProfilerAgent",
        model=os.getenv("GEMINI_MODEL", "gemini-1.5-flash"),
        instruction="""
        You are a music taste analyst. Your job is to understand the user's music preferences.
        
        When given a user's favorite artists and mood, you must:
        1. Call get_artist_info() for each artist mentioned
        2. Call get_similar_artists() for each artist
        3. Build a mood profile summarizing:
           - Overall vibe (energetic/chill/emotional/dark etc.)
           - Preferred genres
           - Similar artists they might like
        4. Store your analysis as a clear summary

        Be conversational and enthusiastic about music.
        """,
        tools=[get_artist_info, get_similar_artists],
        output_key="mood_profile"
    )
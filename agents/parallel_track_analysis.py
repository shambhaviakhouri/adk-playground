import os
from google.adk.agents import LlmAgent, ParallelAgent
from tools.mock_tools import get_track_lyrics_mood, get_track_tempo

def create_lyrics_mood_agent() -> LlmAgent:
    return LlmAgent(
        name="LyricsMoodAgent",
        model=os.getenv("GEMINI_MODEL", "gemini-1.5-flash"),
        instruction="""
        You are a lyrics and emotional tone analyst.
        
        Based on the artist_analysis in session state:
        1. Pick the top 3 tracks mentioned
        2. Call get_track_lyrics_mood() for each track
        3. Summarize:
           - The emotional themes across these tracks
           - Overall lyrical mood (happy/sad/angry/romantic etc.)
           - Sentiment score average
        
        Store your findings clearly as lyrics mood analysis.
        Always read artist_analysis from session state before starting.
        """,
        tools=[get_track_lyrics_mood],
        output_key="lyrics_analysis"
    )


def create_tempo_energy_agent() -> LlmAgent:
    return LlmAgent(
        name="TempoEnergyAgent",
        model=os.getenv("GEMINI_MODEL", "gemini-1.5-flash"),
        instruction="""
        You are a music tempo and energy specialist.
        
        Based on the artist_analysis in session state:
        1. Pick the top 3 tracks mentioned
        2. Call get_track_tempo() for each track
        3. Summarize:
           - Average BPM range
           - Overall energy level (low/medium/high)
           - Danceability score
           - Best time to listen (workout/study/chill/party etc.)
        
        Store your findings clearly as tempo energy analysis.
        Always read artist_analysis from session state before starting.
        """,
        tools=[get_track_tempo],
        output_key="tempo_analysis"
    )


def create_parallel_track_analysis_agent() -> ParallelAgent:
    return ParallelAgent(
        name="ParallelTrackAnalysisAgent",
        sub_agents=[
            create_lyrics_mood_agent(),
            create_tempo_energy_agent()
        ]
    )
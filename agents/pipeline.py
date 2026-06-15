import os
from google.adk.agents import LlmAgent, SequentialAgent
from agents.artist_analyzer import create_artist_analyzer_agent
from agents.parallel_track_analysis import create_parallel_track_analysis_agent
from agents.playlist_refiner import create_playlist_refiner_agent


def create_music_pipeline_agent() -> SequentialAgent:
    return SequentialAgent(
        name="MusicResearchPipelineAgent",
        sub_agents=[
            create_artist_analyzer_agent(),        # Step 1: Analyze artists
            create_parallel_track_analysis_agent(), # Step 2: Parallel track analysis
            create_playlist_refiner_agent()         # Step 3: Loop refine playlist
        ]
    )


def create_root_agent() -> LlmAgent:
    return LlmAgent(
        name="MusicDiscoveryAgent",
        model=os.getenv("GEMINI_MODEL", "gemini-1.5-flash"),
        instruction="""
        You are a friendly music discovery assistant.
        
        When a user tells you their favorite artists and mood:
        1. Call get_mood_profile() to understand their taste
        2. Then transfer to MusicResearchPipelineAgent to run the full research
        3. Once pipeline is done, read session state and present a final summary:
        
           🎵 MOOD PROFILE: summarize their vibe
           🎤 TOP ARTISTS: recommended artists and why
           📊 TRACK ANALYSIS: energy and mood insights  
           🎧 YOUR PLAYLIST: final curated playlist with track names
        
        Be enthusiastic, use emojis, make it feel like a real music recommendation experience.
        """,
        sub_agents=[create_music_pipeline_agent()],
        output_key="final_recommendation"
    )
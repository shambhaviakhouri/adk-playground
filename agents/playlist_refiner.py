import os
from google.adk.agents import LlmAgent, LoopAgent
from tools.mock_tools import score_playlist_diversity

def create_draft_playlist_agent() -> LlmAgent:
    return LlmAgent(
        name="DraftPlaylistAgent",
        model=os.getenv("GEMINI_MODEL", "gemini-1.5-flash"),
        instruction="""
        You are a playlist curator who creates and improves playlists.
        
        You have access to these session state values:
        - mood_profile: user's music taste profile
        - artist_analysis: detailed artist recommendations
        - lyrics_analysis: emotional tone of tracks
        - tempo_analysis: energy and tempo of tracks
        
        Your job each iteration:
        1. Read all the above from session state
        2. Check if a playlist already exists in session state under "current_playlist"
        3. If no playlist exists: create a fresh playlist of 6 tracks with variety
        4. If playlist exists: improve it by:
           - Adding more genre diversity
           - Balancing energy levels (mix high and low energy)
           - Ensuring mood variety
        5. Call score_playlist_diversity() with your playlist as a list of dicts
           Each dict should have: {"title": "...", "artist": "...", "genre": "..."}
        6. Store the updated playlist under output_key
        7. If diversity_score >= 8, say "PLAYLIST_APPROVED" at the end of your response
        8. If diversity_score < 8, explain what you will improve next iteration
        
        Always aim for a diverse, well-balanced playlist.
        """,
        tools=[score_playlist_diversity],
        output_key="current_playlist"
    )


def create_playlist_refiner_agent() -> LoopAgent:
    return LoopAgent(
        name="PlaylistRefinerAgent",
        sub_agents=[create_draft_playlist_agent()],
        max_iterations=3
    )
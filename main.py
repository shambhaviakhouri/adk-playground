import asyncio
import os
from dotenv import load_dotenv
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai.types import Content, Part
from agents.mood_profiler import create_mood_profiler_agent
from agents.pipeline import create_root_agent

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
APP_NAME = "music_discovery"
USER_ID = "user_001"
SESSION_ID = "session_001"

USER_INPUT = """
I love Taylor Swift and Arctic Monkeys. 
My mood is a mix of emotional and indie. 
I want a playlist for a late night drive.
"""

async def run_music_discovery():
    print("\n" + "="*60)
    print("🎵 MUSIC DISCOVERY & PLAYLIST CURATOR — ADK POC")
    print("="*60)

    # Step 1: Run MoodProfilerAgent standalone (LlmAgent demo)
    print("\n📌 STEP 1: Running MoodProfilerAgent (LlmAgent)...")
    print("-"*60)

    session_service = InMemorySessionService()
    session = await session_service.create_session(
        app_name=APP_NAME,
        user_id=USER_ID,
        session_id=SESSION_ID
    )

    mood_agent = create_mood_profiler_agent()
    runner = Runner(
        agent=mood_agent,
        app_name=APP_NAME,
        session_service=session_service
    )

    message = Content(parts=[Part(text=USER_INPUT)])
    async for event in runner.run_async(
        user_id=USER_ID,
        session_id=SESSION_ID,
        new_message=message
    ):
        if event.is_final_response():
            print("✅ Mood Profile Result:")
            if event.content and event.content.parts:
                print(event.content.parts[0].text)

    # Step 2: Run full pipeline (Sequential + Parallel + Loop)
    print("\n📌 STEP 2: Running Full Pipeline (Sequential → Parallel → Loop)...")
    print("-"*60)

    session2_id = "session_002"
    await session_service.create_session(
        app_name=APP_NAME,
        user_id=USER_ID,
        session_id=session2_id
    )

    root_agent = create_root_agent()
    runner2 = Runner(
        agent=root_agent,
        app_name=APP_NAME,
        session_service=session_service
    )

    async for event in runner2.run_async(
        user_id=USER_ID,
        session_id=session2_id,
        new_message=message
    ):
        if event.is_final_response():
            print("✅ Final Recommendation:")
            if event.content and event.content.parts:
                print(event.content.parts[0].text)

    print("\n" + "="*60)
    print("🎉 POC RUN COMPLETE")
    print("="*60)


if __name__ == "__main__":
    asyncio.run(run_music_discovery())
import uuid
import asyncio
from dotenv import load_dotenv

from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

from question_answering_agent.agent import question_answering_agent

load_dotenv()

APP_NAME = "Wik bot"
USER_ID = "s_vik"  

initial_state = {
    "user_name": "Wik",
    "user_preferences": """
        I like to play cricket, ping pong, tennis.
        My favourite food is Indian.
        My favourite TV Show is Breaking Bad"""
}

async def main():
    # Single shared session service (must be reused for create/get/run)
    session_service_stateful = InMemorySessionService()

    # Create NEW session (await!)
    SESSION_ID = str(uuid.uuid4())
    await session_service_stateful.create_session(
        app_name=APP_NAME,
        user_id=USER_ID,
        session_id=SESSION_ID,
        state=initial_state,
    )
    print("CREATED NEW SESSION:")
    print(f"\tSession ID: {SESSION_ID}")

    # Build runner with same session service
    runner = Runner(
        agent=question_answering_agent,
        app_name=APP_NAME,
        session_service=session_service_stateful,
    )

    # Compose user message
    new_message = types.Content(
        role="user",
        parts=[types.Part(text="What's Vik favourite show?")]
    )

    # Run agent (ASYNC)
    async for event in runner.run_async(
        user_id=USER_ID,
        session_id=SESSION_ID,
        new_message=new_message,
    ):
        if event.is_final_response():
            if event.content and event.content.parts:
                print(f"Final Response: {event.content.parts[0].text}")

    print("=== Session Event Exploration =====")

    # Fetch session (await!)
    session = await session_service_stateful.get_session(
        app_name=APP_NAME,
        user_id=USER_ID,
        session_id=SESSION_ID
    )

    print("=== Final Session State ===")
    for key, value in session.state.items():
        print(f"{key}: {value}")

if __name__ == "__main__":
    asyncio.run(main())



# import uuid
# import asyncio

# from dotenv import load_dotenv
# from google.adk.runners import Runner
# from google.adk.sessions import InMemorySessionService
# from google.genai import types
# from question_answering_agent.agent import question_answering_agent

# load_dotenv()


# # Create a new session service to store state
# session_service_stateful = InMemorySessionService()

# initial_state = {
#     "user_name": "Brandon Hancock",
#     "user_preferences": """
#         I like to play Pickleball, Disc Golf, and Tennis.
#         My favorite food is Mexican.
#         My favorite TV show is Game of Thrones.
#         Loves it when people like and subscribe to his YouTube channel.
#     """,
# }

# # Create a NEW session
# APP_NAME = "Wik Bot"
# USER_ID = "s_wik"
# SESSION_ID = str(uuid.uuid4())
# stateful_session = session_service_stateful.create_session(
#     app_name=APP_NAME,
#     user_id=USER_ID,
#     session_id=SESSION_ID,
#     state=initial_state,
# )
# print("CREATED NEW SESSION:")
# print(f"\tSession ID: {SESSION_ID}")

# runner = Runner(
#     agent=question_answering_agent,
#     app_name=APP_NAME,
#     session_service=session_service_stateful,
# )

# new_message = types.Content(
#     role="user", parts=[types.Part(text="What is Wik's favorite TV show?")]
# )

# for event in runner.run(
#     user_id=USER_ID,
#     session_id=SESSION_ID,
#     new_message=new_message,
# ):
#     if event.is_final_response():
#         if event.content and event.content.parts:
#             print(f"Final Response: {event.content.parts[0].text}")

# print("==== Session Event Exploration ====")
# session = session_service_stateful.get_session(
#     app_name=APP_NAME, user_id=USER_ID, session_id=SESSION_ID
# )

# Log final Session state
# print("=== Final Session State ===")
# for key, value in session.state.items():
#     print(f"{key}: {value}")



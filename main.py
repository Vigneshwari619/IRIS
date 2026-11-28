import os
import signal
from dotenv import load_dotenv

from tools import client_tools
from elevenlabs.client import ElevenLabs
from elevenlabs.conversational_ai.conversation import Conversation
from elevenlabs.conversational_ai.default_audio_interface import DefaultAudioInterface

load_dotenv()

agent_id = os.getenv("AGENT_ID")
api_key = os.getenv("ELEVENLABS_API_KEY")
print("using agent:" , agent_id)

elevenlabs = ElevenLabs(api_key=api_key)

def on_agent_response(text):
    print(f"Agent: {text}")
    if "goodbye" in text.lower():
        conversation.end_session()

conversation = Conversation(
    elevenlabs,
    agent_id,
    client_tools=client_tools,
    requires_auth=bool(api_key),
    audio_interface=DefaultAudioInterface(),
    callback_agent_response=on_agent_response,
    callback_user_transcript=lambda t: print(f"User: {t}"),
)

signal.signal(signal.SIGINT, lambda sig, frame: conversation.end_session())

conversation.start_session()
conversation_id = conversation.wait_for_session_end()
print(f"Conversation ID: {conversation_id}")
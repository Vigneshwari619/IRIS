# IRIS - Voice AI Assistant

IRIS is a voice-based personal assistant built with Python and ElevenLabs Agents. You talk to it, and it talks back.
Implemented using ElevenLabs voice Agent which has Web search functionality and responsiveness.

## Features
- Real-time voice conversation
- Web search through DuckDuckGo
- Saves notes to text files by voice command
- Shuts down on a voice command
- Custom client tools connected to the agent

## Tech Stack
- Python
- ElevenLabs Agents (Conversational AI)
- LangChain Community and DuckDuckGo Search
- dotenv

## Setup
1. Clone the repo.
2. Copy `.env.example` to `.env` and add your own AGENT_ID and ELEVENLABS_API_KEY.
3. Install packages: `pip install -r requirements.txt`
4. In the ElevenLabs dashboard, add three Client tools to your agent, named exactly `searchWeb`, `saveToTxt` and `shutDown`, then publish it.
5. Run: `python main.py`

Use headphones, so that the agent doesn't echo itself.

## What I Learned
- Using ElevenLab Agents
- How voice agents connect to code through client tools
- Debugging echo loops and agent publishing
- Keeping API keys out of source code with environment variables

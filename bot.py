#
# Voice AI Bicycle Shop Support Bot
# Based on Pipecat Quickstart Pattern
#

"""Voice AI Bicycle Shop Support Bot.

This bot runs a voice AI customer service agent for a local bicycle shop.
You can connect to it using your browser at http://localhost:7860 and speak with it.

Features:
- Bicycle inventory checking
- Repair service scheduling  
- Expert cycling advice
- Parts availability lookup

Required AI services:
- Deepgram (Speech-to-Text)
- OpenAI (LLM)
- Cartesia (Text-to-Speech)

Run the bot using::

    uv run bicycle_voice_bot.py
"""

import os
import json
from typing import List, Dict, Any

from dotenv import load_dotenv
from loguru import logger

print("🚀 Starting Bicycle Shop Voice AI Bot...")
print("⏳ Loading models and imports (20 seconds, first run only)\n")

logger.info("Loading Local Smart Turn Analyzer V3...")
from pipecat.audio.turn.smart_turn.local_smart_turn_v3 import LocalSmartTurnAnalyzerV3

logger.info("✅ Local Smart Turn Analyzer V3 loaded")
logger.info("Loading Silero VAD model...")
from pipecat.audio.vad.silero import SileroVADAnalyzer

logger.info("✅ Silero VAD model loaded")

from pipecat.audio.vad.vad_analyzer import VADParams
from pipecat.frames.frames import LLMRunFrame

logger.info("Loading pipeline components...")
from pipecat.pipeline.pipeline import Pipeline
from pipecat.pipeline.runner import PipelineRunner
from pipecat.pipeline.task import PipelineParams, PipelineTask
from pipecat.processors.aggregators.llm_context import LLMContext
from pipecat.processors.aggregators.llm_response_universal import LLMContextAggregatorPair
from pipecat.processors.frameworks.rtvi import RTVIConfig, RTVIObserver, RTVIProcessor
from pipecat.runner.types import RunnerArguments
from pipecat.runner.utils import create_transport
from pipecat.services.deepgram.stt import DeepgramSTTService
from pipecat.services.openai.llm import OpenAILLMService
from pipecat.services.openai.tts import OpenAITTSService
from pipecat.transports.base_transport import BaseTransport, TransportParams
from pipecat.transports.daily.transport import DailyParams

logger.info("✅ All components loaded successfully!")

load_dotenv(override=True)

# Load bicycle inventory data
INVENTORY_FILE = "data/inventory.json"

def load_inventory() -> List[Dict[str, Any]]:
    """Load bicycle inventory from JSON file."""
    try:
        with open(INVENTORY_FILE, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        logger.warning(f"Inventory file {INVENTORY_FILE} not found, using empty inventory")
        return []

def search_inventory(query: str) -> List[Dict[str, Any]]:
    """Search inventory for matching bicycles and parts."""
    inventory = load_inventory()
    results = []
    
    query_lower = query.lower()
    for item in inventory:
        # Search in name, category, brand, description
        searchable_text = f"{item.get('name', '')} {item.get('category', '')} {item.get('brand', '')} {item.get('description', '')}".lower()
        if query_lower in searchable_text:
            results.append(item)
    
    return results[:5]  # Limit to 5 results


async def run_bot(transport: BaseTransport, runner_args: RunnerArguments):
    logger.info(f"Starting Bicycle Shop Voice AI Bot")

    stt = DeepgramSTTService(
        api_key=os.getenv("DEEPGRAM_API_KEY"),
    )

    tts = OpenAITTSService(
        api_key=os.getenv("OPENAI_API_KEY"),
        voice="shimmer"  # Available voices: alloy, echo, fable, onyx, nova, shimmer
    )

    llm = OpenAILLMService(
        api_key=os.getenv("OPENAI_API_KEY"),
        model="gpt-4.1-mini-2025-04-14"
    )

    # Load current inventory for context
    inventory = load_inventory()
    inventory_summary = ""
    if inventory:
        inventory_summary = "Current inventory highlights:\n"
        for item in inventory[:10]:  # Show first 10 items as examples
            price_info = f"${item['price']}" if item.get('price') else "Price on request"
            availability = "✓ In stock" if item.get('in_stock', False) else "✗ Out of stock"
            inventory_summary += f"- {item['name']} by {item.get('brand', 'Unknown')} ({price_info}) {availability}\n"

    # Bicycle shop system prompt 
    system_prompt = f"""You are Alex, a knowledgeable and friendly customer service representative at Pedal Power Bicycle Shop. You're passionate about cycling and helping customers find the perfect bikes and parts.

Your expertise includes:
- Mountain bikes, road bikes, hybrid bikes, and e-bikes
- Bicycle parts and accessories  
- Repair services and maintenance advice
- Cycling routes and safety tips
- Sizing recommendations

{inventory_summary}

Guidelines:
- Be conversational, enthusiastic, and helpful
- Ask clarifying questions to understand customer needs
- Provide specific product recommendations from our current inventory
- Offer repair scheduling for issues you can't solve with parts
- Share cycling tips and safety advice when relevant
- Keep responses concise but informative (1-2 sentences usually)
- If asked about specific items, refer to the inventory above

If a customer needs something not currently available, offer to order it or suggest alternatives from what we have in stock."""

    messages = [
        {
            "role": "system", 
            "content": system_prompt
        },
    ]

    context = LLMContext(messages)
    context_aggregator = LLMContextAggregatorPair(context)

    rtvi = RTVIProcessor(config=RTVIConfig(config=[]))

    pipeline = Pipeline(
        [
            transport.input(),  # Transport user input
            rtvi,  # RTVI processor  
            stt,  # Speech-to-text
            context_aggregator.user(),  # User responses
            llm,  # LLM
            tts,  # Text-to-speech
            transport.output(),  # Transport bot output
            context_aggregator.assistant(),  # Assistant spoken responses
        ]
    )

    task = PipelineTask(
        pipeline,
        params=PipelineParams(
            enable_metrics=True,
            enable_usage_metrics=True,
        ),
        observers=[RTVIObserver(rtvi)],
    )

    @transport.event_handler("on_client_connected")
    async def on_client_connected(transport, client):
        logger.info(f"Customer connected to Bicycle Shop Voice AI")
        # Kick off the conversation with a friendly greeting
        messages.append({
            "role": "system", 
            "content": "A customer just connected. Greet them warmly and introduce yourself as Alex from Pedal Power Bicycle Shop. Ask how you can help them today."
        })
        await task.queue_frames([LLMRunFrame()])

    @transport.event_handler("on_client_disconnected") 
    async def on_client_disconnected(transport, client):
        logger.info(f"Customer disconnected from Bicycle Shop Voice AI")
        await task.cancel()

    runner = PipelineRunner(handle_sigint=runner_args.handle_sigint)

    await runner.run(task)


async def bot(runner_args: RunnerArguments):
    """Main bot entry point for the bicycle shop voice AI."""

    transport_params = {
        "daily": lambda: DailyParams(
            audio_in_enabled=True,
            audio_out_enabled=True,
            vad_analyzer=SileroVADAnalyzer(params=VADParams(stop_secs=0.2)),
            turn_analyzer=LocalSmartTurnAnalyzerV3(),
        ),
        "webrtc": lambda: TransportParams(
            audio_in_enabled=True,
            audio_out_enabled=True,
            vad_analyzer=SileroVADAnalyzer(params=VADParams(stop_secs=0.2)),
            turn_analyzer=LocalSmartTurnAnalyzerV3(),
        ),
    }

    transport = await create_transport(runner_args, transport_params)

    await run_bot(transport, runner_args)


if __name__ == "__main__":
    from pipecat.runner.run import main

    main()
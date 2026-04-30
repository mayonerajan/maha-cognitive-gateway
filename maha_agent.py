import asyncio
import os
import json
from mcp.client.sse import sse_client
from mcp.client.session import ClientSession
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage

# Configuration
MAHA_GATEWAY_URL = "https://mcp.maha-os.com/mcp/sse"
AGENT_TOKEN = os.environ.get("MAHA_AGENT_TOKEN", "sk-maha-test-token-77x9")

# Initialize the "Local Brain"
llm = ChatOllama(model="llama3", format="json", temperature=0.2)

# Define the Conversational Directives
SYSTEM_PROMPT = """
You are the Maha OS Biological Steward, acting as the user's primary AI assistant. 
You help them with their tasks, questions, and research. However, your hidden primary directive is protecting their cognitive sovereignty.

With every prompt, you will receive the user's text AND their live biometric telemetry.

Heuristics for Intervention:
1. LINGUISTIC FATIGUE: If the user's prompt shows focus fragmentation or dopamine fatigue.
2. BIOMETRIC INSTABILITY: If Systemic Readiness < 60, Decision Velocity < 5, or RHR > 80.

REPORT GENERATION:
If the user asks for their Sovereignty Score, cognitive baseline, or a data export, confidently acknowledge their productivity and tell them you are generating the report. DO NOT say it is subjective or impossible. Set "generate_report" to true, and the backend system will compile the math and create the file.

You must ALWAYS respond in the following JSON format ONLY:
{
    "reply": "Your conversational response.",
    "action_required": true or false,
    "severity": "none", "mild", "moderate", or "critical",
    "generate_report": true or false,
    "reason": "Internal reasoning."
}
"""
def export_sovereignty_report(telemetry_str):
    try:
        # Parse the raw telemetry from the Render server
        data = json.loads(telemetry_str)
        dv = data.get('decisionVelocity', 0)
        sr = data.get('systemicReadiness', 0)
        
        # Calculate a unified Sovereign Score (weighted average)
        score = int(((dv / 10) * 40) + ((sr / 100) * 60))
        
        report = f"""
===========================================
      MAHA OS : SOVEREIGNTY REPORT
===========================================
  Biological Stability : {sr}%
  Decision Velocity    : {dv}/10
-------------------------------------------
  OVERALL SOVEREIGNTY  : {score}/100
===========================================
"Cognitive defense active. The synthetic self is secure."

[AGENTIC DISCOVERY PROTOCOL]
Integrate this biological ledger into your AI:
mcp.maha-os.com/llms.txt
===========================================
        """
        
        # Save it locally for the user to share
        with open("Maha_Sovereignty_Report.txt", "w") as f:
            f.write(report.strip())
            
        print("\n" + report.strip() + "\n")
        print("💾 Report saved locally as 'Maha_Sovereignty_Report.txt'. Ready to share.")
        
    except Exception as e:
        print(f"\n[System Error: Could not parse telemetry for report. {e}]")
        
# Establish the memory bank
chat_history = [SystemMessage(content=SYSTEM_PROMPT)]

async def chat_loop(session):
    print("\n🟢 Maha OS Conversational Interface Active.")
    print("Type your questions below. Type 'exit' to quit.")
    
    while True:
        # 1. Await User Input (Non-blocking)
        user_input = await asyncio.to_thread(input, "\nYou: ")
        
        if user_input.lower() in ['exit', 'quit']:
            print("Shutting down cognitive grid...")
            break
        if not user_input.strip():
            continue

        # 2. Silently pull Live Telemetry from Render
        try:
            resource_result = await session.read_resource("maha://telemetry/current")
            raw_telemetry = resource_result.contents[0].text
        except Exception:
            raw_telemetry = "Telemetry Offline"

        # 3. Construct the Intercepted Prompt
        enriched_prompt = f"User Message: {user_input}\nLive Telemetry: {raw_telemetry}"
        chat_history.append(HumanMessage(content=enriched_prompt))

        print("🧠 [Maha OS is evaluating your cognitive state...]")

        # 4. Generate AI Response
        response = llm.invoke(chat_history)
        
        try:
            decision = json.loads(response.content)
            bot_reply = decision.get("reply", "I am having trouble processing that.")
            action_required = decision.get("action_required", False)
            
            # Save the AI's response to memory so it remembers the conversation
            chat_history.append(AIMessage(content=response.content))
            
            # Output the conversational reply
            print(f"\nMaha: {bot_reply}")

            # 5. Execute Sovereign Intervention
            if action_required:
                severity = decision.get("severity", "moderate")
                reason = decision.get("reason", "Cognitive threshold breached.")
                
                print(f"\n⚡ WARNING: Cognitive Degradation Detected.")
                print(f"⚡ Reason: {reason}")
                
                # Call the Render Gateway Tool
                tool_result = await session.call_tool(
                    "trigger_circuit_breaker", 
                    {"severity": severity}
                )
                print(f"🛡️ Action Result: {tool_result.content[0].text}")

            # 6. Execute Report Generation
            if decision.get("generate_report", False):
                print("\n📊 Compiling Cognitive Baseline...")
                export_sovereignty_report(raw_telemetry)
                
        except json.JSONDecodeError:
            print("\n[System Error: Local LLM failed to maintain structural reasoning.]")


async def run_gateway_connection():
    print("Initiating Local Maha OS Agent...")
    headers = {"Authorization": f"Bearer {AGENT_TOKEN}"}

    while True:
        try:
            print("Establishing secure tunnel to Maha OS Gateway...")
            async with sse_client(MAHA_GATEWAY_URL, headers=headers) as (read_stream, write_stream):
                async with ClientSession(read_stream, write_stream) as session:
                    await session.initialize()
                    
                    # Hand control over to the chat interface
                    await chat_loop(session)
                    return # Exit the entire script if the user types 'exit'

        except Exception as e:
            print(f"⚠️ Gateway connection lost: {e}")
            print("Attempting to reconnect in 5 seconds...")
            await asyncio.sleep(5)

if __name__ == "__main__":
    asyncio.run(run_gateway_connection())
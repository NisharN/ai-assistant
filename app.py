"""

Simple chat example using MCPagent with built-in conversation memory

This example demonstrates how to use the MCPAgent with its built-in
conversation history capablities for better contextual interactions

special thanks to https://github.com/microsoft/playwright-mcp for the server

"""

import asyncio

from dotenv import load_dotenv
from langchain_groq import ChatGroq

from mcp_use import MCPAgent,MCPClient
import os

async def run_memory_chat():
    """Run a chat using MCPAgent's built-in conversation memory"""
    #Load environment variables for api keys
    load_dotenv()
    os.environ['GROQ_API_KEY']=os.getenv("GROQ_API_KEY")

    config_file='browser_mcp.json'

    print('Intializing chat...')

    #Create MCP client and agent with memory enabled

    client=MCPClient.from_config_file(config_file)
    llm=ChatGroq(model="qwen-qwq-32b")

    #Create agent with memory_enabled=true

    agent=MCPAgent(
       llm=llm,
       client=client,
       max_steps=15,
       memory_enabled=True
    )


print("/n===== Interactive MCP Chat =====")
print('Type "exit" to end the chat')
print("Type 'clear' to clear conversation history")
print("=============================")

try:
    #main chat loop
    while true:
        #Get user input
        user_input=input("\nYou:")
        if user_input.lower() in ['exit','quit']:
            print('Ending conversation')
            break

        #check for exit command
        if user_input.lower()=='clear':
            agent.clear_conversation_history()
            print("Conversation history cleared")
            continue
        
        
        #Get response from agent
        print("/Assistant:",end="",flush=True) 

        try:
            #Run the agent with the user input (memory handling is automatic)
            response=await agent.run(user_input)
            print(response)

        except Exception as e:
            print(f"\nError: {e}")

        finally:
            #cleanup
            if client and client.sessions:
                await client.close_all_sessions()

if __name__=="__main__":
    asyncio.run(run_memory_chat())

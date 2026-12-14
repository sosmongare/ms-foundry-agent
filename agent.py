
import asyncio
import os

from azure.identity import DefaultAzureCredential
from agent_framework.foundry import FoundryAgent
from dotenv import load_dotenv

load_dotenv()


async def main():

    # Connect to the existing Foundry agent
    agent = FoundryAgent(
        project_endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"],
        agent_name=os.environ["FOUNDRY_AGENT_NAME"],
        agent_version=os.environ["FOUNDRY_AGENT_VERSION"],
        credential=DefaultAzureCredential()
    )

    # Send a message to the agent
    result = await agent.run(
        "Hello, what can you help me with?"
    )

    # Display the response
    print(result)


if __name__ == "__main__":
    asyncio.run(main())

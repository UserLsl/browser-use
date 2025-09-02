import asyncio
from browser_use import Agent
from browser_use.llm import ChatAnthropic

async def browser_use():

    agent = Agent(
        task="Entre no mercado livre, busque por notebooks, filtre por notebooks da marca Dell e com preço até 3000 reais. Depois, tire um print da tela com os resultados da busca.",
        llm=ChatAnthropic(model="claude-sonnet-4-20250514"),
    )       

    await agent.run()

if __name__ == "__main__":
    asyncio.run(browser_use())

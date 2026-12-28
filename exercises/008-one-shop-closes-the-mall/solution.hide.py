import asyncio
import logging

CAUSE = "One shop took more than 0.2 seconds, and nobody caught its TimeoutError, so gather lost all the answers"

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
logger = logging.getLogger("mall")


async def call_shop(name, sales, delay):
    await asyncio.sleep(delay)  # Simulates the wait for a server
    return f"{name}: {sales}"


async def ask_shop(name, sales, delay):
    try:
        async with asyncio.timeout(0.2):
            return await call_shop(name, sales, delay)
    except TimeoutError:
        logger.warning("%s didn't answer in time", name)
        return f"{name}: no answer"


async def build_report(shops):
    return await asyncio.gather(*[ask_shop(*shop) for shop in shops])


shops = [("Books", 320, 0.05), ("Toys", 150, 2), ("Shoes", 410, 0.1)]
print(asyncio.run(build_report(shops)))

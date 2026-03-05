import asyncio
import os
from dotenv import load_dotenv

load_dotenv()

async def main():
    print("Hello from mcp-course!")
    print(f"Favorite movie: {os.getenv('FAVORITE_MOVIE')}")

if __name__ == "__main__":
    asyncio.run(main())

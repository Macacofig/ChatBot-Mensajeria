import asyncio

from sqlalchemy import text

from app.core.database import AsyncSessionLocal


async def test_connection():
    async with AsyncSessionLocal() as session:
        result = await session.execute(text("SELECT VERSION()"))
        version = result.scalar_one()
        print(f"MySQL conectado: {version}")


if __name__ == "__main__":
    asyncio.run(test_connection())
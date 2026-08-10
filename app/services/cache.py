import os
import redis.asyncio as redis
from typing import Optional

REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")

# Ініціалізуємо асинхронний клієнт Redis
redis_client = redis.from_url(REDIS_URL, decode_responses=True)


class CacheService:
    @staticmethod
    async def get_category(merchant_name: str) -> Optional[str]:
        """Отримує категорію з кешу Redis за назвою мерчанта."""
        try:
            key = f"merchant:{merchant_name.lower().strip()}"
            return await redis_client.get(key)
        except Exception as e:
            print(f"Redis get error: {e}")
            return None

    @staticmethod
    async def set_category(merchant_name: str, category: str, expire_seconds: int = 86400 * 7) -> None:
        """Зберігає категорію в Redis на 7 днів."""
        try:
            key = f"merchant:{merchant_name.lower().strip()}"
            await redis_client.set(key, category, ex=expire_seconds)
        except Exception as e:
            print(f"Redis set error: {e}")

    @staticmethod
    async def set_categories_batch(merchant_mapping: dict[str, str], expire_seconds: int = 86400 * 7) -> None:
        """Зберігає декілька закешованих мерчантів за один раз."""
        try:
            async with redis_client.pipeline(transaction=True) as pipe:
                for merchant, category in merchant_mapping.items():
                    key = f"merchant:{merchant.lower().strip()}"
                    pipe.set(key, category, ex=expire_seconds)
                await pipe.execute()
        except Exception as e:
            print(f"Redis batch set error: {e}")
import asyncio
from app.services.cache import CacheService

async def main():
    print("Записуємо значення в Redis...")
    await CacheService.set_category("ATB-Market", "Продукти")
    
    result = await CacheService.get_category("ATB-Market")
    print(f"Отримано з Redis: {result}")

if __name__ == "__main__":
    asyncio.run(main())
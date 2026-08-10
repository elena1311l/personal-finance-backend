from typing import List, Dict
from app.services.categorizer import categorize_by_rules as regex_categorize 
from app.services.cache import CacheService
from app.services.llm_categorizer import LLMCategorizerService


class TransactionProcessor:
    @staticmethod
    async def process_merchants(merchants: List[str]) -> Dict[str, str]:
        """
        Приймає список назв мерчантів і повертає словник {merchant_raw: category}.
        """
        results: Dict[str, str] = {}
        unrecognized: List[str] = []

        # 1. Перевіряємо локальний Regex та Redis кеш
        for merchant in merchants:
            if not merchant:
                continue
            
            # Рівень 1: Regex з Milestone 1
            cat = regex_categorize(merchant)
            if cat and cat != "Інше":
                results[merchant] = cat
                continue

            # Рівень 2: Перевірка в Redis
            cached_cat = await CacheService.get_category(merchant)
            if cached_cat:
                results[merchant] = cached_cat
                continue

            # Якщо ніде не знайшли — додаємо до списку на обробку в LLM
            unrecognized.append(merchant)

        # Прибираємо дублікати перед відправкою в LLM
        unique_unrecognized = list(set(unrecognized))

        # 3. Рівень 3: Пакетна (Batched) обробка через LLM
        if unique_unrecognized:
            print(f"Відправляємо в LLM {len(unique_unrecognized)} невідомих мерчантів...")
            llm_results = await LLMCategorizerService.categorize_batch(unique_unrecognized)
            
            new_cache_items: Dict[str, str] = {}
            for item in llm_results:
                results[item.merchant_raw] = item.category
                new_cache_items[item.merchant_raw] = item.category

            # Записуємо нові розпізнані категорії в Redis батчем
            if new_cache_items:
                await CacheService.set_categories_batch(new_cache_items)

        # Для тих, хто навіть після LLM не розпізнався, ставимо "Інше"
        for merchant in merchants:
            if merchant not in results:
                results[merchant] = "Інше"

        return results
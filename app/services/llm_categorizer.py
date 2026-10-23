import os
from typing import List
from openai import AsyncOpenAI
from app.schemas.llm import BatchCategorizationResponse, CategorizedItem

# Беремо API ключ з змінних оточення
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "dummy-key-for-testing")

client = AsyncOpenAI(api_key=OPENAI_API_KEY)


class LLMCategorizerService:
    @staticmethod
    async def categorize_batch(merchants: List[str]) -> List[CategorizedItem]:
        """
        Відправляє список мерчантів батчем у LLM та повертає структурований список категорій.
        """
        if not merchants or not OPENAI_API_KEY:
            return []

        prompt = f"""
        Ти — фінансовий асистент. Твоє завдання — визначити категорію витрат для кожного мерчанта зі списку.
        Категорії мають бути короткими та зрозумілими українською мовою (наприклад: Продукти, Транспорт, Кафе та ресторани, Авто, Здоров'я, Розваги, Комуналка, Інше).
        
        Список мерчантів для категоризації:
        {merchants}
        """

        try:
            # Використовуємо parse та response_format для гарантованого JSON під Pydantic
            completion = await client.beta.chat.completions.parse(
                model="gpt-4o-mini",  # Дешева, швидка та розумна модель для таких задач
                messages=[
                    {"role": "system", "content": "Ти класифікатор банківських транзакцій."},
                    {"role": "user", "content": prompt},
                ],
                response_format=BatchCategorizationResponse,
            )

            # Отримуємо вже провалідований Pydantic об'єкт
            result: BatchCategorizationResponse = completion.choices[0].message.parsed
            return result.items

        except Exception as e:
            print(f"Помилка при виклику LLM API: {e}")
            return []
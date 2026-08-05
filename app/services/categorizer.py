import re

MERCHANT_RULES = {
    r"atb|silpo|fora|novus|varus|ashan|velmart": "Groceries",
    r"wog|okko|socar|ukrnafta|klo|motto": "Car/Fuel",
    r"uber|bolt|uklon|metro": "Transport",
    r"kyivstar|lifecell|vodafone": "Utilities/Mobile",
    r"pharmacy|podorozhnyk|dsk|anc": "Healthcare",
    r"mcdonalds|kfc|puzata khata": "Restaurants"
}

def categorize_by_rules(description: str) -> str:
    desc_lower = description.lower()
    for pattern, category in MERCHANT_RULES.items():
        if re.search(pattern, desc_lower):
            return category
    return "Uncategorized"
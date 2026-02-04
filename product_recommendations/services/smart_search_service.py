from openai import OpenAI
from django.conf import settings
from django.db.models import Q

from product_recommendations.models import Product, Category, SearchQuery

client = OpenAI(api_key=settings.OPENAI_API_KEY)


class SmartSearchService:
    def __init__(self, user=None):
        self.user = user

    def build_prompt(self, query):
        return f"""
User search query:
"{query}"

TASK:
Return a Python list of relevant keywords and category names.
Example:
["fashion", "clothing", "apparel"]
ONLY return the list.
"""

    def call_openai(self, prompt):
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
        )
        return response.choices[0].message.content

    def smart_search(self, query):
        # Save query
        SearchQuery.objects.create(
            user=self.user,
            query_text=query,
            ai_interpretation="Smart search executed",
        )

        # ---- Basic keyword extraction (safe fallback) ----
        keywords = query.lower().split()

        # ---- Category-aware search ----
        products = Product.objects.filter(is_active=True)

        q_filter = Q()

        for word in keywords:
            q_filter |= Q(name__icontains=word)
            q_filter |= Q(description__icontains=word)
            q_filter |= Q(category__name__icontains=word)

        products = products.filter(q_filter).distinct()

        # ---- Fallback: return popular products if empty ----
        if not products.exists():
            products = Product.objects.filter(is_active=True)[:10]

        return products

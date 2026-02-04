from openai import OpenAI
from django.conf import settings
from collections import Counter

from product_recommendations.models import (
    UserInteraction,
    OrderItem,
    Product,
    Recommendation
)

# Initialize OpenAI client
client = OpenAI(api_key=settings.OPENAI_API_KEY)


class OpenAIRecommendationService:
    """
    Generates AI-based recommendations and returns
    - Top 5 recommended products
    - All products (for table view)
    """

    def __init__(self, user):
        self.user = user

    # -------------------------------------------------
    # 1. Aggregate user behaviour
    # -------------------------------------------------
    def get_user_behavior(self):
        interactions = UserInteraction.objects.filter(user=self.user)
        purchases = OrderItem.objects.filter(order__user=self.user)

        interaction_summary = Counter()
        purchase_summary = Counter()

        for interaction in interactions:
            interaction_summary[interaction.product.category.name] += 1

        for item in purchases:
            purchase_summary[item.product.category.name] += item.quantity

        return dict(interaction_summary), dict(purchase_summary)

    # -------------------------------------------------
    # 2. Build OpenAI prompt
    # -------------------------------------------------
    def build_prompt(self, interaction_summary, purchase_summary):
        return f"""
You are an intelligent product recommendation engine.

User interaction summary (category → count):
{interaction_summary or "No interaction data"}

User purchase history (category → quantity):
{purchase_summary or "No purchase data"}

TASK:
1. Infer the user's preferences.
2. Recommend EXACTLY 5 product categories.
3. Output ONLY category names, one per line.
"""

    # -------------------------------------------------
    # 3. Call OpenAI
    # -------------------------------------------------
    def call_openai(self, prompt):
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a recommendation engine."},
                {"role": "user", "content": prompt},
            ],
            temperature=0.3,
        )
        return response.choices[0].message.content

    # -------------------------------------------------
    # 4. Generate recommendations
    # -------------------------------------------------
    def get_recommended_products(self, limit=5):
        interaction_summary, purchase_summary = self.get_user_behavior()
        prompt = self.build_prompt(interaction_summary, purchase_summary)
        ai_response = self.call_openai(prompt)

        recommended_categories = [
            line.strip()
            for line in ai_response.splitlines()
            if line.strip()
        ][:5]

        products = (
            Product.objects.filter(
                category__name__in=recommended_categories,
                is_active=True
            )
            .distinct()[:limit]
        )

        # Persist recommendations (optional)
        score = 1.0
        for product in products:
            Recommendation.objects.update_or_create(
                user=self.user,
                product=product,
                defaults={"score": round(score, 2)}
            )
            score = max(score - 0.1, 0.1)

        return products

    # -------------------------------------------------
    # 5. Get all products (table view)
    # -------------------------------------------------
    def get_all_products(self):
        return Product.objects.filter(is_active=True)

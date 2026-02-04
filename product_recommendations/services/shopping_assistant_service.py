from openai import OpenAI
from django.conf import settings
from django.db.models import Q

from product_recommendations.models import (
    Product,
    ChatMessage,
)

client = OpenAI(api_key=settings.OPENAI_API_KEY)

class ShoppingAssistantService:
    """
    OpenAI-powered shopping assistant
    """

    def __init__(self, user=None):
        self.user = user

    def get_product_context(self, query):
        """
        Fetch relevant products based on user query
        """
        products = Product.objects.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query) |
            Q(category__name__icontains=query),
            is_active=True
        )[:5]

        context = []
        for p in products:
            context.append(
                f"""
Product: {p.name}
Category: {p.category.name}
Price: {p.price}
Stock: {p.stock}
Description: {p.description}
"""
            )
        return "\n".join(context) if context else "No matching products found."

    def build_prompt(self, user_message):
        product_context = self.get_product_context(user_message)

        return f"""
You are a virtual shopping assistant for an e-commerce website.

Your responsibilities:
- Answer product-related questions
- Explain specifications
- Check availability
- Suggest alternatives
- Be concise and helpful

Product Context:
{product_context}

User Question:
{user_message}
"""

    def ask(self, message):
        # Save user message
        ChatMessage.objects.create(
            user=self.user,
            role="user",
            message=message
        )

        prompt = self.build_prompt(message)

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful shopping assistant."},
                {"role": "user", "content": prompt},
            ],
            temperature=0.3,
        )

        reply = response.choices[0].message.content

        # Save assistant reply
        ChatMessage.objects.create(
            user=self.user,
            role="assistant",
            message=reply
        )

        return reply

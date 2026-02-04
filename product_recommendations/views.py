from django.shortcuts import render
from django.contrib.auth.models import User

from product_recommendations.services.openai_service import (
    OpenAIRecommendationService
)
from product_recommendations.models import UserInteraction


def dashboard_view(request):
    """
    Dashboard showing:
    - Top 5 recommended products (cards)
    - All products (table)
    """

    # Prefer admin, fallback to user with data
    user = User.objects.filter(id=1).first()

    if not UserInteraction.objects.filter(user=user).exists():
        user_id = (
            UserInteraction.objects
            .values_list("user_id", flat=True)
            .distinct()
            .first()
        )
        user = User.objects.get(id=user_id)

    service = OpenAIRecommendationService(user)

    context = {
        "recommended_products": service.get_recommended_products(limit=5),
        "all_products": service.get_all_products(),
    }

    return render(request, "recommendations/recommendations.html", context)

from django.shortcuts import render, get_object_or_404
from .models import Product

def product_detail_view(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    return render(request, "recommendations/product_detail.html", {"product": product})

from django.urls import path
from product_recommendations.api.views import RecommendationAPIView

from django.urls import path
from product_recommendations.api.views import RecommendationAPIView
from product_recommendations.api.views import SmartSearchAPIView
from product_recommendations.api.views import ShoppingAssistantAPIView
from product_recommendations.api.views import ReviewSummaryAPIView

urlpatterns = [
    path("recommendations/", RecommendationAPIView.as_view(), name="api-recommendations"),
    path("smart-search/", SmartSearchAPIView.as_view(), name="smart-search"),
    path("chatbot/", ShoppingAssistantAPIView.as_view(), name="shopping-chatbot"),
    path(
        "products/<int:product_id>/review-summary/",
        ReviewSummaryAPIView.as_view(),
        name="review-summary",
    ),
]

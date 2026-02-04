from django.urls import path
from product_recommendations.views import dashboard_view
from product_recommendations.views import product_detail_view

urlpatterns = [
    path("recommendations/", dashboard_view, name="ui-recommendations"),
    path("products/<int:product_id>/", product_detail_view, name="product-detail"),
]

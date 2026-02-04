from rest_framework import serializers
from product_recommendations.models import Product, Recommendation

class ProductSerializer(serializers.ModelSerializer):
    category = serializers.StringRelatedField()

    class Meta:
        model = Product
        fields = ['id', 'name', 'category', 'price', 'description']

class RecommendationSerializer(serializers.ModelSerializer):
    product = ProductSerializer()

    class Meta:
        model = Recommendation
        fields = ['product', 'score', 'created_at']

from rest_framework import serializers
from smartshop.models import ProductRecommendation


class ProductRecommendationSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source="product.name")
    category = serializers.CharField(source="product.category.name")

    class Meta:
        model = ProductRecommendation
        fields = [
            "product_name",
            "category",
            "score",
            "reason",
        ]

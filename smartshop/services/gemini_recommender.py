import json
import google.generativeai as genai
from django.conf import settings
from django.db import transaction
from smartshop.models import (
    Product,
    UserProductInteraction,
    ProductRecommendation,
)

# -------------------------------
# Gemini configuration
# -------------------------------
genai.configure(api_key=settings.GEMINI_API_KEY)

class GeminiRecommendationService:
    """
    Handles AI-based product recommendations using Gemini
    """

    # Use "gemini-1.5-flash" if "gemini-3-flash" gives a 404 error
    MODEL_NAME = "gemini-3-flash" 

    @classmethod
    def generate_recommendations(cls, user, top_n=5):
        """
        Main entry point used by Views / APIs
        """
        interactions = UserProductInteraction.objects.filter(user=user)

        if not interactions.exists():
            return []

        summary = cls._build_interaction_summary(interactions)
        prompt = cls._build_prompt(summary, top_n)

        model = genai.GenerativeModel(cls.MODEL_NAME)
        response = model.generate_content(prompt)

        categories = cls._parse_response(response.text)
        cls._save_recommendations(user, categories)

        return categories

    @staticmethod
    def get_recommendations(user_id=None):
        """
        TEMP/Demo data method (Merged from your second class)
        """
        return [
            {"name": "Wireless Headphones", "reason": "Popular among users interested in audio devices"},
            {"name": "Smart Watch", "reason": "Frequently bought with fitness products"},
            {"name": "Bluetooth Speaker", "reason": "Trending electronics item"}
        ]

    @staticmethod
    def _build_interaction_summary(interactions):
        summary = {}
        for interaction in interactions:
            category = interaction.product.category.name
            summary[category] = summary.get(category, 0) + interaction.interaction_value
        return summary

    @staticmethod
    def _build_prompt(summary, top_n):
        return f"""
        You are an intelligent product recommendation engine.
        USER INTEREST SUMMARY: {json.dumps(summary, indent=2)}
        TASK:
        1. Recommend top {top_n} product categories
        2. Assign a relevance score (0–1)
        3. Explain reasoning briefly
        Return STRICT JSON only:
        [
          {{ "category": "Electronics", "score": 0.91, "reason": "User frequently interacts with electronics" }}
        ]
        """

    @staticmethod
    def _parse_response(text):
        try:
            # Clean possible markdown formatting from Gemini response
            clean_json = text.replace("```json", "").replace("```", "").strip()
            return json.loads(clean_json)
        except json.JSONDecodeError:
            raise ValueError(f"Gemini response is not valid JSON: {text}")

    @staticmethod
    @transaction.atomic
    def _save_recommendations(user, category_recos):
        ProductRecommendation.objects.filter(user=user).delete()
        for reco in category_recos:
            products = Product.objects.filter(category__name=reco["category"])[:2]
            for product in products:
                ProductRecommendation.objects.create(
                    user=user,
                    product=product,
                    score=reco["score"],
                    reason=reco["reason"],
                )
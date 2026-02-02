from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from smartshop.models import ProductRecommendation
from smartshop.services.gemini_recommender import GeminiRecommendationService
from smartshop.serializers import ProductRecommendationSerializer
 


class GeminiRecommendationAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        # 1️⃣ Generate / refresh recommendations
        GeminiRecommendationService.generate_recommendations(request.user)

        # 2️⃣ Fetch saved recommendations
        recommendations = ProductRecommendation.objects.filter(
            user=request.user
        )

        # 3️⃣ Serialize
        serializer = ProductRecommendationSerializer(
            recommendations, many=True
        )

        return Response(serializer.data)

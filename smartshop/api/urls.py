
from django.urls import path
from smartshop.views import GeminiRecommendationAPIView
from smartshop.views import gemini_recommendations_ui
# from smartshop.Views import GeminiRecommendationAPIView

urlpatterns = [
    path(
        "recommendations/gemini/",
        GeminiRecommendationAPIView.as_view(),
        name="gemini-recommendations"),
        
        path( 
             "recommendations/",
        gemini_recommendations_ui,
        name="gemini-recommendations-ui"),
    
]

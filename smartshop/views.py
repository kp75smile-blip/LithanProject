from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from smartshop.services.gemini_recommender import GeminiRecommendationService

import requests

from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.shortcuts import render


@login_required
def gemini_recommendations_ui(request):
    """
    UI view that consumes the Gemini REST API
    """
    api_url = "http://127.0.0.1:8000/smartshop/recommendations/gemini/"

    headers = {}
    cookies = request.COOKIES  # session auth support

    response = requests.get(api_url, headers=headers, cookies=cookies)

    recommendations = []
    if response.status_code == 200:
        recommendations = response.json()

    return render(
        request,
        "smartshop/gemini_recommendations.html",
        {"recommendations": recommendations},
    )





class GeminiRecommendationAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            recos = GeminiRecommendationService.generate_recommendations(
                request.user
            )
            return Response(recos, status=status.HTTP_200_OK) 

        except Exception as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )



#from smartshop.models import SmartShopProduct, SmartShopPurchaseOrder
#@api_view(['GET'])
# def recommend_products(request,user_id):
 #   ordered_products = SmartShopPurchaseOrder.objects.filter(user_id=user_id)
  #  purchased_product = [order.product for order in ordered_products]
   # all_products = list(SmartShopProduct.objects.values_list('name', flat=True))
   # prompt = f"""
#The user has purchased these products: {purchased_product}.
#From the following catalog, recommend up to 2 products they might like,
#excluding products they already purchased: {all_products}.
#List the recommended products exactly as they appear in the catalog, separated by 
#commas.
#"""
    #genai.configure(api_key=settings.GEMINI_API_KEY)
    #model = genai.GenerativeModel("gemini-2.0-flash")
    #response = model.generate_content(prompt)
    #recommended_names = [name.strip() for name in response.text.split(',') if 
    #name.strip() not in purchased_product]
    #recommended_products = SmartShopProduct.objects.filter(name__in=recommended_names)
    #SmartShopProduct.objects.filter(name__in=recommended_names)
    #recommend_serializer = ProductSerializer(recommended_products, many=True)
    #all_products_objects = SmartShopProduct.objects.all()
    #all_products_serializer = ProductSerializer(all_products_objects, many=True)
    #return Response(
#{
#"AIrecommend" : recommend_serializer.data,
#"AllProducts" : all_products_serializer.data
#}
#)

# Create your views here.

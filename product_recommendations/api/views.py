from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from django.contrib.auth.models import User

from product_recommendations.models import Recommendation, UserInteraction
from product_recommendations.serializers import ProductSerializer, RecommendationSerializer
from product_recommendations.services.openai_service import OpenAIRecommendationService
from product_recommendations.services.smart_search_service import SmartSearchService
from product_recommendations.services.shopping_assistant_service import ShoppingAssistantService
from product_recommendations.services.review_summary_service import ReviewSummaryService
from product_recommendations.models import Product, ReviewSummary

class RecommendationAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        # 1️⃣ Prefer admin user
        user = User.objects.filter(id=1).first()

        # 2️⃣ If admin has no interactions, fallback to any user with data
        if not UserInteraction.objects.filter(user=user).exists():
            user_id = (
                UserInteraction.objects
                .values_list("user_id", flat=True)
                .distinct()
                .first()
            )
            user = User.objects.get(id=user_id)

        service = OpenAIRecommendationService(user)
        service.generate_recommendations()

        recommendations = Recommendation.objects.filter(user=user).order_by("-score")
        serializer = RecommendationSerializer(recommendations, many=True)

        return Response(serializer.data)

class SmartSearchAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        query = request.GET.get("q", "").strip()

        if not query:
            return Response([])  # 👈 MUST be a list

        service = SmartSearchService(
            user=request.user if request.user.is_authenticated else None
        )

        products = service.smart_search(query)

        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data)

class ShoppingAssistantAPIView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        print("🔥 Chatbot API called")
        print("📩 Payload:", request.data)

        message = request.data.get("message", "").strip()

        if not message:
            return Response({"reply": "Please ask a question."})

        service = ShoppingAssistantService(
            user=request.user if request.user.is_authenticated else None
        )

        reply = service.ask(message)
        return Response({"reply": reply})
    
# Review Summary API View
class ReviewSummaryAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, product_id):
        product = Product.objects.get(id=product_id)

        summary, created = ReviewSummary.objects.get_or_create(product=product)

        if created or not summary.summary_text:
            service = ReviewSummaryService(product)
            service.generate_summary()
            summary.refresh_from_db()

        return Response({
            "summary": summary.summary_text,
            "pros": summary.pros,
            "cons": summary.cons,
            "sentiment": summary.sentiment,
        })

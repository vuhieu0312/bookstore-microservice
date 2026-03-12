from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Avg
from .models import Review
from .serializers import ReviewSerializer


class ReviewListCreate(APIView):
    def get(self, request):
        reviews = Review.objects.all()
        serializer = ReviewSerializer(reviews, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ReviewSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)


class ReviewDetail(APIView):
    def get(self, request, pk):
        try:
            review = Review.objects.get(pk=pk)
        except Review.DoesNotExist:
            return Response({"error": "Review not found"}, status=404)
        serializer = ReviewSerializer(review)
        return Response(serializer.data)

    def put(self, request, pk):
        try:
            review = Review.objects.get(pk=pk)
        except Review.DoesNotExist:
            return Response({"error": "Review not found"}, status=404)
        serializer = ReviewSerializer(review, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

    def delete(self, request, pk):
        try:
            review = Review.objects.get(pk=pk)
        except Review.DoesNotExist:
            return Response({"error": "Review not found"}, status=404)
        review.delete()
        return Response(status=204)


class BookReviews(APIView):
    """All reviews and average rating for a specific book."""

    def get(self, request, book_id):
        reviews = Review.objects.filter(book_id=book_id)
        avg = reviews.aggregate(avg_rating=Avg('rating'))['avg_rating']
        serializer = ReviewSerializer(reviews, many=True)
        return Response({
            "book_id": book_id,
            "average_rating": round(avg, 2) if avg else None,
            "review_count": reviews.count(),
            "reviews": serializer.data,
        })

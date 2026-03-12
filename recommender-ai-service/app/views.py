from rest_framework.views import APIView
from rest_framework.response import Response
from django.conf import settings
import requests


class RecommendationsView(APIView):
    """
    Returns top-rated books as recommendations.
    Aggregates data from book-service and comment-rate-service.

    Query params:
      - customer_id (optional): reserved for future personalisation
      - limit (optional, default=5): max books to return
    """

    def get(self, request):
        limit = int(request.query_params.get('limit', 5))

        # Fetch all books
        try:
            r_books = requests.get(f"{settings.BOOK_SERVICE_URL}/books/", timeout=5)
            books = r_books.json()
        except requests.exceptions.RequestException:
            return Response({"error": "Cannot reach book-service"}, status=503)

        # Fetch all reviews from comment-rate-service
        try:
            r_reviews = requests.get(f"{settings.COMMENT_RATE_SERVICE_URL}/reviews/", timeout=5)
            reviews = r_reviews.json()
        except requests.exceptions.RequestException:
            reviews = []

        # Compute average rating per book
        ratings: dict[int, list[int]] = {}
        for rev in reviews:
            bid = rev.get('book_id')
            rating = rev.get('rating')
            if bid is not None and rating is not None:
                ratings.setdefault(bid, []).append(rating)

        avg_ratings: dict[int, float] = {
            bid: sum(rs) / len(rs) for bid, rs in ratings.items()
        }

        # Annotate books with their average rating and sort descending
        for book in books:
            book['average_rating'] = avg_ratings.get(book['id'])

        # Books with ratings first (sorted desc), then unrated books
        rated = sorted(
            [b for b in books if b['average_rating'] is not None],
            key=lambda b: b['average_rating'],
            reverse=True,
        )
        unrated = [b for b in books if b['average_rating'] is None]
        recommended = (rated + unrated)[:limit]

        return Response({
            "count": len(recommended),
            "recommendations": recommended,
        })

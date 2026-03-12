from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Book, Publisher, Category
from .serializers import BookSerializer, PublisherSerializer


# ── CATEGORY ──────────────────────────────────────────────────────────────────
class CategoryListView(APIView):
    """Trả về tất cả giá trị enum Category."""
    def get(self, request):
        data = [{'value': v, 'display': d} for v, d in Category.choices]
        return Response(data)


# ── PUBLISHER ─────────────────────────────────────────────────────────────────
class PublisherListCreate(APIView):
    def get(self, request):
        publishers = Publisher.objects.all()
        return Response(PublisherSerializer(publishers, many=True).data)

    def post(self, request):
        serializer = PublisherSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)


class PublisherDetail(APIView):
    def _get(self, pk):
        try:
            return Publisher.objects.get(pk=pk)
        except Publisher.DoesNotExist:
            return None

    def get(self, request, pk):
        obj = self._get(pk)
        if not obj:
            return Response({'error': 'Publisher not found'}, status=404)
        return Response(PublisherSerializer(obj).data)

    def put(self, request, pk):
        obj = self._get(pk)
        if not obj:
            return Response({'error': 'Publisher not found'}, status=404)
        s = PublisherSerializer(obj, data=request.data)
        if s.is_valid():
            s.save()
            return Response(s.data)
        return Response(s.errors, status=400)

    def patch(self, request, pk):
        obj = self._get(pk)
        if not obj:
            return Response({'error': 'Publisher not found'}, status=404)
        s = PublisherSerializer(obj, data=request.data, partial=True)
        if s.is_valid():
            s.save()
            return Response(s.data)
        return Response(s.errors, status=400)

    def delete(self, request, pk):
        obj = self._get(pk)
        if not obj:
            return Response({'error': 'Publisher not found'}, status=404)
        obj.delete()
        return Response(status=204)


# ── BOOK ──────────────────────────────────────────────────────────────────────
class BookListCreate(APIView):
    def get(self, request):
        qs = Book.objects.select_related('publisher').all()
        # Filters
        category = request.query_params.get('category')
        publisher_id = request.query_params.get('publisher_id')
        search = request.query_params.get('search')
        if category:
            qs = qs.filter(category=category)
        if publisher_id:
            qs = qs.filter(publisher_id=publisher_id)
        if search:
            qs = qs.filter(title__icontains=search) | qs.filter(author__icontains=search)
        return Response(BookSerializer(qs, many=True).data)

    def post(self, request):
        serializer = BookSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)


class BookDetail(APIView):
    def _get(self, pk):
        try:
            return Book.objects.select_related('publisher').get(pk=pk)
        except Book.DoesNotExist:
            return None

    def get(self, request, pk):
        book = self._get(pk)
        if not book:
            return Response({'error': 'Book not found'}, status=404)
        return Response(BookSerializer(book).data)

    def put(self, request, pk):
        """updateBook() — thay thế toàn bộ thông tin sách."""
        book = self._get(pk)
        if not book:
            return Response({'error': 'Book not found'}, status=404)
        s = BookSerializer(book, data=request.data)
        if s.is_valid():
            s.save()
            return Response(s.data)
        return Response(s.errors, status=400)

    def patch(self, request, pk):
        """updateBook() — cập nhật một phần thông tin sách."""
        book = self._get(pk)
        if not book:
            return Response({'error': 'Book not found'}, status=404)
        # Dùng method updateBook() trên model nếu có field hợp lệ
        data = {k: v for k, v in request.data.items()}
        updated = book.updateBook(**data)
        return Response(BookSerializer(updated).data)

    def delete(self, request, pk):
        book = self._get(pk)
        if not book:
            return Response({'error': 'Book not found'}, status=404)
        book.delete()
        return Response(status=204)


class BookUpdatePrice(APIView):
    """PATCH /books/<pk>/price/ — updatePrice() chỉ cập nhật giá."""
    def patch(self, request, pk):
        try:
            book = Book.objects.get(pk=pk)
        except Book.DoesNotExist:
            return Response({'error': 'Book not found'}, status=404)
        new_price = request.data.get('price')
        if new_price is None:
            return Response({'error': 'Thiếu trường price'}, status=400)
        try:
            updated = book.updatePrice(new_price)
            return Response(BookSerializer(updated).data)
        except Exception as e:
            return Response({'error': str(e)}, status=400)

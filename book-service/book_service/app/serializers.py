from rest_framework import serializers
from .models import Book, Publisher, Category


class PublisherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Publisher
        fields = '__all__'


class CategoryChoiceSerializer(serializers.Serializer):
    value   = serializers.CharField()
    display = serializers.CharField()


class BookSerializer(serializers.ModelSerializer):
    publisher_detail  = PublisherSerializer(source='publisher', read_only=True)
    category_display  = serializers.CharField(source='get_category_display', read_only=True)

    class Meta:
        model  = Book
        fields = '__all__'

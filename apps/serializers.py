
from datetime import date

from rest_framework.fields import SerializerMethodField
from rest_framework.serializers import ModelSerializer

from apps.models import Book


class BookSerializer(ModelSerializer):
    is_classic = SerializerMethodField()

    class Meta:
        model = Book
        fields = 'id', 'title', 'published_year', 'author', 'is_classic', 'total_copies', 'author', 'rating'

    def get_is_classic(self, obj):
        return date.today().year - obj.published_year >= 10

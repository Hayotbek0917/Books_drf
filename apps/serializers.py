from drf_spectacular.utils import extend_schema
from rest_framework.fields import IntegerField, SerializerMethodField, DateTimeField
from rest_framework.serializers import ModelSerializer
from drf_spectacular.utils import extend_schema
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

from apps.models.posts import Product


class ProductModelSerializer(ModelSerializer):
    favorites_count = SerializerMethodField()
    is_favorited = SerializerMethodField()
    category_name = SerializerMethodField()

    class Meta:
        model = Product
        fields = 'title', 'price', 'description', 'favorites_count', 'is_favorited', 'category', 'category_name'
        read_only_fields = ('category_name',)

    def get_favorites_count(self, obj):
        return getattr(obj, 'favorites_count', obj.favorites.count())

    def get_is_favorited(self, obj):
        request = self.context.get('request')
        if not request or not request.user.is_authenticated:
            return False

        return getattr(obj,'is_favorited',obj.favorites.filter(user=request.user).exists())

    def get_category_name(self, obj: Product):
        return obj.category_id


class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        data = cls.token_class.for_user(user)
        data.payload['role'] = user.role
        return data

from django.contrib.admin import actions
from django.db.models import Exists, OuterRef, Value, BooleanField
from django.db.models.aggregates import Count
from django_filters.rest_framework import DjangoFilterBackend
from drf_spectacular.utils import extend_schema

from rest_framework.filters import OrderingFilter, SearchFilter
from rest_framework.generics import ListCreateAPIView
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet
from rest_framework_simplejwt.views import TokenObtainPairView

from apps.models.posts import Product, Favorite

from apps.serializers import ProductModelSerializer, CustomTokenObtainPairSerializer



class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer

# @extend_schema(tags=['Product'])
class ProductModelViewSet(ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductModelSerializer
    base_permissions = []

    def get_queryset(self):
        qs = super().get_queryset()
        user = self.request.user

        if user.is_authenticated:
            key = Exists(Favorite.objects.filter(product_id=OuterRef('pk'), user=user))
        else:
            key = Value(False, output_field=BooleanField())
        return qs.annotate(favorites_count=Count('favorites'), is_favorited=key)

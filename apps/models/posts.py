from django.db.models import Model, ForeignKey, CASCADE, ManyToManyField
from django.db.models.fields import CharField, TextField, DateTimeField, PositiveIntegerField, BooleanField, \
    DecimalField


class Category(Model):
    name = CharField(max_length=255)


class Product(Model):
    title = CharField(max_length=255)
    description = TextField(blank=True)
    price = DecimalField(max_digits=10, decimal_places=2)
    category = ForeignKey('apps.Category', CASCADE, related_name='products')
    is_active = BooleanField(default=True)
    created_at = DateTimeField(auto_now=True)


class Favorite(Model):
    user = ForeignKey('apps.User', CASCADE, related_name='favorites')
    product = ForeignKey('apps.Product', CASCADE, related_name='favorites')

    class Meta:
        unique_together = (
            ('user', 'product'),
        )

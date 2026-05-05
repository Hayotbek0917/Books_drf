from django.db.models import Model, CharField, ForeignKey, CASCADE, IntegerField, ImageField, DateTimeField, \
    BooleanField, FloatField, Count, Q, F, Manager
from django.db import models


class BookManager(Manager):
    def annotate_with_availability(self):
        return self.get_queryset().annotate(borrowed_count=Count("borrowed", filter=Q(borrowed__returned=False)),
                                            available_copies=F("borrowed_count") - F("total_copies"))




class Book(Model):
    title = CharField(max_length=100)
    author = ForeignKey("apps.User", CASCADE, related_name="books")
    published_year = IntegerField()
    rating = FloatField()
    total_copies = IntegerField()
    image = ImageField(upload_to="books/")
    objects = BookManager()


class Borrow(Model):
    book = ForeignKey("apps.Book", CASCADE, related_name="borrowed")
    user = ForeignKey("apps.User", CASCADE, related_name="borrowed_books")
    borrowed_at = DateTimeField(auto_now_add=True)
    returned = BooleanField(default=False)

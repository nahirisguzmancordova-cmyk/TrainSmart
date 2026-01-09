from django.db import models
from django.contrib.auth import get_user_model
from django.utils import timezone
from django.utils.text import slugify
from ckeditor.fields import RichTextField


User = get_user_model()

class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, blank=True, null=True)
    featured = models.BooleanField(default=False)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = "Categories"  # 👈 esto corrige el nombre en el admin

class Article(models.Model):
    title = models.CharField(max_length=200)
    introduction = models.TextField(default="Sin introduccion")
    slug = models.SlugField(unique=True, max_length=255)
    image = models.ImageField(null=True, blank=True)
    body = RichTextField()
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="articles_created")
    categories = models.ManyToManyField(Category, related_name="articles_many")
    status = models.BooleanField(default=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="articles_authored", null=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name="articles_single")
    created_at = models.DateTimeField( default=timezone.now)

    def __str__(self):
        return self.title

RATING_CHOICES = [
    (5, "5 ⭐"),
    (4, "4 ⭐"),
    (3, "3 ⭐"),
    (2, "2 ⭐"),
    (1, "1 ⭐"),
]

class Rating(models.Model):
    value = models.FloatField()
    description = models.CharField(max_length=255)
    article = models.ForeignKey(Article, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    created = models.DateTimeField(auto_now_add=True)
    status = models.BooleanField(default=True)

    def __str__(self):
        return self.user.username

    class Meta:
        verbose_name = "Rating"
        verbose_name_plural = "Ratings"
        ordering = ['-created']


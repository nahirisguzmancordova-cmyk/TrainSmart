from manage_post import views
from django.urls import path
from django.urls import path
from django.urls import path
from .views import (
    IndexView, CategoryDetailView, ListAllCategoriesView, ShowPostDetailView, RatingCreateView,
    ArticleListCreateAPI, ArticleDetailAPI, CategoryListCreateAPI, RatingListCreateAPI
)

urlpatterns = [
    # Vistas HTML
    path('', IndexView.as_view(), name='index'),
    path('category/<slug:slug>/', CategoryDetailView.as_view(), name='category_detail'),
    path('categories/', ListAllCategoriesView.as_view(), name='all_categories'),
    path('article/<slug:slug>/', ShowPostDetailView.as_view(), name='post'),
    path('rating/create/', RatingCreateView.as_view(), name='rating-create'),

    # Vistas API
    path('api/articles/', ArticleListCreateAPI.as_view(), name='article-list-create'),
    path('api/articles/<int:pk>/', ArticleDetailAPI.as_view(), name='article-detail'),
    path('api/categories/', CategoryListCreateAPI.as_view(), name='category-list-create'),
    path('api/ratings/', RatingListCreateAPI.as_view(), name='rating-list-create'),
]




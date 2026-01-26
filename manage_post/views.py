from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView
from django.views.generic.edit import FormMixin
from manage_post.models import Article, Category
from manage_post.forms import CommentForm
##
from rest_framework import generics
from .models import Article, Category, Rating
from .serializers import ArticleSerializer, CategorySerializer, RatingSerializer

##
from django.urls import reverse_lazy
from django.views.generic.edit import CreateView
from .models import Rating
from django.contrib.auth import get_user_model
User = get_user_model()

class IndexView(ListView):
    model = Article
    template_name = 'manage_post/index.html'


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        #Enviar un articulo: estado=True
        context['articles'] = Article.objects.filter(status=True)


        #Obtener la informacion de las categorias destacadas
       # context['navbar_category'] = Category.objects.filter(featured=True)
        context['navbar_category'] = Category.objects.filter(featured=True).exclude(slug='')
        return context


class CategoryDetailView(DetailView):
    model = Category
    template_name = 'manage_post/category_detail.html'
    context_object_name = 'category'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        #Enviar articulos activos de acuerdo a su categoria
        context['articles'] = Article.objects.filter(status=True).filter(
            categories=self.object
        )

         #Obtener la informacion de las categorias destacadas
       # context['navbar_category'] = Category.objects.filter(featured=True)
        context['navbar_category'] = Category.objects.filter(featured=True).exclude(slug='')
        return context


class ListAllCategoriesView(ListView):
    model = Category
    template_name = 'manage_post/category_list.html'
    context_object_name = 'categories'


class ShowPostDetailView(FormMixin, DetailView):
    model = Article
    template_name = 'manage_post/article_detail.html'
    form_class = CommentForm
    context_object_name = 'article'

    def post(self, request, *args, **kwargs):
        form = self.get_form()
        if form.is_valid():
            return self.form_valid(form)
        else:
            return self.form_invalid(form)

    def form_valid(self, form):
        form.instance.article = Article.objects.get(slug=self.kwargs['slug'])
        form.instance.user = User.objects.get(id=self.request.user.id)
        form.save()
        return super().form_valid(form)


        form.save()
        return super().form_valid(form)


    def get_success_url(self):
        return reverse_lazy('post',kwargs={'slug': self.kwargs['slug']})

class RatingCreateView(CreateView):
    model = Rating
    fields = ['value', 'description', 'article', 'user', 'status']

    def get_success_url(self):
        # Redirige al detalle del artículo usando el name 'post'
        return reverse_lazy('post', kwargs={'slug': self.object.article.slug})


# API para listar y crear artículos
class ArticleListCreateAPI(generics.ListCreateAPIView):
    queryset = Article.objects.filter(status=True)
    serializer_class = ArticleSerializer

# API para detalle de un artículo
class ArticleDetailAPI(generics.RetrieveUpdateDestroyAPIView):
    queryset = Article.objects.all()
    serializer_class = ArticleSerializer

# API para categorías
class CategoryListCreateAPI(generics.ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

# API para ratings
class RatingListCreateAPI(generics.ListCreateAPIView):
    queryset = Rating.objects.all()
    serializer_class = RatingSerializer

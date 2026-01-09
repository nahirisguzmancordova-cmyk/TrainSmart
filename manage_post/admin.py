from django.contrib import admin
from .models import Category, Article, Rating


class ArticleAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('title',)}
    # Campos que se muestran en el formulario del admin
    fields = [
        'title',
        'introduction',
        'slug',
        'image',
        'body',
        'user',
        'author',        # 👈 aquí incluyes el campo author
        'categories',
        'status',
        'category',
        'created_at'
    ]
    #Devolver articulos relacionados con el usuario
    def get_queryset(self, request):
        if request.user.is_superuser:
            return Article.objects.all()
        else:
            return Article.objects.filter(user_id=request.user)
    # Opcional: columnas que se ven en la lista de artículos
    list_display = ('title', 'author', 'status', 'created_at')
    list_filter = ('status', 'categories', 'author')
    search_fields = ('title', 'introduction', 'body')

class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}
    list_display = ('name', 'slug', 'featured')
    search_fields = ('name',)

admin.site.register(Category, CategoryAdmin)
admin.site.register(Article, ArticleAdmin)
admin.site.register(Rating)

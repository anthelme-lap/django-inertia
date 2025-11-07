import json
from inertia import render
from backend.blog_categories.models import BlogCategories

class BlogCategoriesView:
    def list_categories(request):
        categories = BlogCategories.objects.all().order_by('-created_at')
        return render(request, "CategorieList", {'categories': categories})

    def category_detail(request, slug):
        category = BlogCategories.objects.get(slug=slug)
        return render(request, "CategoryDetail", {'category': category})

    def create_category(request):
        errors = {}
        if request.method == 'POST':
            data = json.loads(request.body)
            if not data.get('title'):
                errors['title'] = "Le titre est requis."
            if errors:
                return render(request, "CategorieCreate", {'errors': errors})
            categorie = BlogCategories.objects.create(title=data.get('title'))
            return render(request, "CategorieDetail", {'categorie': categorie})
        return render(request, "CategorieCreate")

    def edit_categorie(request, slug):
        categorie = BlogCategories.objects.get(slug=slug)
        if request.method == 'POST':
            data = request.POST
            categorie.title = data.get('title')
            categorie.save()
            return render(request, "CategorieDetail", {'categorie': categorie})
        return render(request, "CategorieEdit", {'categorie': categorie})

    def delete_categorie(request, slug):
        categorie = BlogCategories.objects.get(slug=slug)
        categorie.delete()
        return render(request, "CategorieList", {})


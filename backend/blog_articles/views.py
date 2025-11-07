from inertia import render
from backend.blog_articles.models import BlogArticles
import json
from backend.blog_categories.models import BlogCategories

class BlogArticleView:
    def list_articles(request):
        articles = BlogArticles.objects.filter(status='published').order_by('-created_at')
        return render(request, "ArticleList", {'articles': articles})
    
    def article_detail(request, slug):
        article = BlogArticles.objects.get(slug=slug, status='published')
        return render(request, "ArticleDetail", {'article': article})
    
    def create_article(request):
        errors = {}
        if request.method == 'POST':
            data = json.loads(request.body)
            if not data.get('title'):
                errors['title'] = "Le titre est requis."
                
            if not data.get('slug'):
                errors['slug'] = "Le slug est requis."
            if not data.get('id_categorie'):
                errors['id_categorie'] = "Veuillez sélectionner une catégorie."
            
            
            if not data.get('image'):
                errors['image'] = "Veuillez sélectionner une image."

            if not data.get('content'):
                errors['content'] = "Le contenu est requis."

            if errors:
                return render(request, "ArticleCreate", {'errors': errors})

            categorie = BlogCategories.objects.get(id=data.get('id_categorie'))
            article = BlogArticles.objects.create(
                title=data.get('title'),
                image=data.get('image'),
                slug=data.get('slug'),
                content=data.get('content'),
                status=data.get('status', 'draft'),
                id_categorie=categorie
            )
            return render(request, "ArticleDetail", {'article': article})
        return render(request, "ArticleCreate")
    
    
    def edit_article(request, slug):
        article = BlogArticles.objects.get(slug=slug)
        if request.method == 'POST':
            data = request.POST
            article.title = data.get('title')
            article.content = data.get('content')
            article.status = data.get('status', article.status)
            article.save()
            return render(request, "ArticleDetail", {'article': article})
        return render(request, "ArticleEdit", {'article': article})
    
    
    def delete_article(request, slug):
        article = BlogArticles.objects.get(slug=slug)
        article.delete()
        return render(request, "ArticleList", {})
    
    
    def activate_article(request, slug):
        article = BlogArticles.objects.get(slug=slug)
        if article.status == 'published':
            article.status = 'draft'
        else:
            article.status = 'published'
            article.save()
        return render(request, "ArticleDetail", {'article': article})
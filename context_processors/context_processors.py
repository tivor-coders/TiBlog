from blog.models import Post , Category

def recent_articles(request):
    recent_articles = Post.objects.all().order_by('-created','-updated')[:3]
    return {'recent_articles':recent_articles}


def categories(requset):
    categories = Category.objects.all()
    return {'categories':categories}
from .models import Category, Collection

def categories_collections(request):
    categories = Category.objects.all()
    collections = Collection.objects.all()
    context = {
        'categories': categories,
        'collections': collections
    }
    return (context)

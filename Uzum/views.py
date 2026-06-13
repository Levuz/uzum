from django.shortcuts import render
from django.core.paginator import Paginator
from .models import Post

def index(request):
    return render(request, "index.html")
def navigation(request):
     return render(request, "navigation.html")

def footer(request):
   return render(request, "footer.html")

def post_list(request):
    posts = Post.objects.all()
    paginator = Paginator(posts, 5)
    page = paginator.get_page(request.GET.get('page', 1))
    
    if request.headers.get('HX-Request'):
        return render(request, 'Uzum/list.html', {'page': page, 'htmx': True})
    
    return render(request, 'Uzum/list.html', {'page': page, 'htmx': False})


def home(request):
    return render(request, 'home.html')
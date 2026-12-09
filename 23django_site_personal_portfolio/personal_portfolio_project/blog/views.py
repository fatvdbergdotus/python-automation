from django.shortcuts import render

# Create your views here.
def all_blogs(request):
    from .models import Blog
    # so we only get the 5 most recent blogs
    blogs = Blog.objects.order_by('-created_at')[:5]
    return render(request, 'blog/all_blogs.html', {'blogs': blogs})
from django.shortcuts import render, get_object_or_404

# Create your views here.
def all_blogs(request):
    from .models import Blog
    # so we only get the 5 most recent blogs
    blogs = Blog.objects.order_by('-created_at')[:5]
    blogs_count = Blog.objects.count()
    return render(request, 'blog/all_blogs.html', {'blogs': blogs, 'blogs_count': blogs_count})

def blog_detail(request, blog_id):
    from .models import Blog
    blog = get_object_or_404(Blog, id=blog_id)
    return render(request, 'blog/blog_detail.html', {'blog': blog})

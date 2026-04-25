from django.shortcuts import render, get_object_or_404
from blog.models import Post
from django.core.paginator import Paginator, PageNotAnInteger, EmptyPage

# from django.http import HttpResponse, JsonResponse

def blog_view(request, cat_name=None, author_username=None):
    # posts = Post.objects.all()  --> use {% if status == 1 %} and {% endif %} in html structure
    posts = Post.objects.filter(status=1)
    if cat_name:
        posts = posts.filter(category__name=cat_name)
    if author_username:
        posts = posts.filter(author__username=author_username)

    # pagination posts
    posts = Paginator(posts,2)
    try:
        page_number = request.GET.get('page')
        posts = posts.get_page(page_number)

    except PageNotAnInteger:
        posts = posts.get_page(page_number)
    
    except EmptyPage:
        posts = posts.get_page(1)

    # context = {'posts': posts, 'page_number};page_number
    context = {'posts': posts}
    return render(request, 'blog/blog-home.html', context)

def blog_single(request, pid):
    # context= { 'title':'test title', 'content':'test content', 'auther':'test person'}
    # post = Post.objects.get(id=pid)
    # post = get_object_or_404(Post, id=pid, status=1)
    # contxt = {'post': post}
    posts = Post.objects.filter(status=1)
    contxt = {'post': posts}
    # return render(request, 'blog/blog-single.html', content, contxt)
    return render(request, 'blog/blog-single.html', contxt)

def blog_category(request,cat_name):
    posts = Post.objects.filter(status=1)
    posts = posts.filter(category__name=cat_name)
    context = {'posts': posts}
    return render(request, 'blog/blog-home.html', context)

def blog_search(request):
    posts = Post.objects.filter(status=1)
    if request.method == 'GET':
        # print(request.GET.get('s'))
        if s := request.GET.get('s'):
            # posts = posts.filter(content__contains=request.GET.get('s'))
            posts = posts.filter(content__contains=s)
    context = {'posts': posts}
    return render(request, 'blog/blog-home.html', context)
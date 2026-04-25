from django.contrib import admin
from django.urls import path
from blog.views import *

app_name= 'blog'

urlpatterns = [
    # path('url address', 'view', name)
    # path('home/', index_view),
    path('', blog_view, name='index'),
    # path('single/', blog_single, name= 'single'),
    path('<int:pid>', blog_single, name='single'),
    path('author/<str:author_username>', blog_view, name='author'),
    path('search/', blog_search, name='search'),
    path('category/<str:cat_name>', blog_view, name='search'),
]
from django.contrib import admin
from django.urls import path
from website.views import *

app_name= 'website'

urlpatterns = [
    # path('url address', 'view', name)
    # path('home/', index_view),
    path('', index_view, name= 'index'),
    path('about/', about_view, name= 'about'),
    path('contact/', contact_view, name= 'contact'),
    # path('blog/', blog_view),
    # path('test', test_view, name='test'),
    # path('/newsletter', newsletter_views, name='newsletter')
]
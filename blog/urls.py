from . import views
from django.urls import path

app_name = 'blog'

urlpatterns = [
    path('blog/<slug:slug>/', views.post_detail , name='post_detail'),
    path('blog' , views.post_list , name='post_list')
]
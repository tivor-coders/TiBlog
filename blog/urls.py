from . import views
from django.urls import path

app_name = 'blog'

urlpatterns = [
    path('blog/<slug:slug>/', views.post_detail , name='post_detail'),
    path('blog' , views.PostListView.as_view() , name='post_list'),
    path('blog1' , views.UserBlogListView.as_view() , name='post_list1'),
    path('category/<int:pk>/',views.category_details , name="category_detail"),
    path('like/<slug:slug>/<int:pk>',views.like , name="like"),
    path('search/',views.search , name="search"),
    path('blog1/<slug:slug>/edit', views.UpdateMassageView.as_view() , name="post_edit"),
    path('blog1/delete/<slug:slug>/', views.DeletePostView.as_view() , name="post_delete"),
    path('contact_us', views.contact_us , name="contact_us"),
    path('red/',views.HomePageRedirect.as_view() , name="red"),
    
]
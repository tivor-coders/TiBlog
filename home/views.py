from django.shortcuts import render
from blog.models import Post
# Create your views here.
def home(request):
    Posts = Post.objects.all()
    recent_posts = Post.objects.all().order_by('-created','-updated')[:3]
    return render(request , 'home/index.html' , {'posts':Posts , 'recent': recent_posts})
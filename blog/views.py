from django.shortcuts import render , get_object_or_404
from .models import Post
# Create your views here.
def post_detail(request , slug):
    details = Post.objects.get(slug = slug)
    return render(request , 'blog/post-details.html' , {'details' : details})



def post_list(request):
    posts = Post.objects.all()
    return render(request , 'blog/post_list.html' , {'posts':posts})
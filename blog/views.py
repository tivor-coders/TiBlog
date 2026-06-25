from django.shortcuts import render , get_object_or_404 ,redirect
from .models import Post , Category , Comment , Message , Like
from django.http import JsonResponse
from django.core.paginator import Paginator
from .forms import ContactUsForm , MessageForm
from django.views.generic.base import View , TemplateView , RedirectView
from django.views.generic import ListView , DetailView , FormView , CreateView , UpdateView , DeleteView
# Create your views here.
def post_detail(request , slug):
    details = get_object_or_404(Post ,slug=slug)
    if request.method == 'POST':
        parent_id = request.POST.get('parent_id')
        body = request.POST.get('body')
        
        Comment.objects.create(body=body , article=details , user= request.user ,parent_id=parent_id)
    total_likes =Like.objects.count()
    if request.user.is_authenticated:
            if request.user.likes.filter(post__slug=slug , user_id=request.user.id).exists():
                islike = True
            else:
                islike = False

    
    return render(request , 'blog/post-details.html' , {'details' : details ,'islike':islike , 'total_likes':total_likes})



def post_list(request):
    posts = Post.objects.all()
    page_number = request.GET.get('page')
    paginator = Paginator(posts, 1)
    object_list = paginator.get_page(page_number)
    return render(request , 'blog/blog.html' , {'posts':object_list})



def category_details(request , pk=None):
    category = get_object_or_404(Category , id=pk)
    posts = category.posts.all()
    return render(request , 'blog/blog.html', {'posts':posts})






def search(request):
    q = request.GET.get('q')
    articles = Post.objects.filter(title__icontains=q)
    page_number = request.GET.get('page')
    paginator = Paginator(articles, 1)
    object_list = paginator.get_page(page_number)
    return render(request ,  "blog/blog.html" , {'posts':object_list})


def contact_us(request):
    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            form.save()
        
        
    else:
      form = MessageForm()
    return render(request , 'blog/contact_us.html' , {'form':form})






class HomePageRedirect(RedirectView):
    # url ='/'
    pattern_name = 'home_app:home'

# class PostList(TemplateView):
    
#     template_name = 'blog/blog.html'

#     def get_context_data(self, **kwargs):
#         context = super().get_context_data(**kwargs)
#         context['posts'] = Post.objects.all()
#         return context
        
class PostDetailView(DetailView):
    model = Post
    template_name = 'blog/post-details.html'
    context_object_name = 'details'
    


    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_likes'] =Like.objects.count()
        if self.request.user.is_authenticated:
            if self.request.user.likes.filter(post__slug=self.object.slug , user_id=self.request.user.id).exists():
                context['islike'] = True
            else:
                context['islike'] = False
        return context
    

    

class PostListView(ListView):
    model = Post
    context_object_name = 'posts'
    paginate_by = 1



class ContactUsview(FormView):
    template_name = 'blog/contact_us.html'
    form_class = MessageForm
    success_url = '/'


    def form_valid(self, form):
        form_data = form.cleaned_data
        Message.objects.create(**form_data)
        return super().form_valid(form)



class MessageView(CreateView):
    model = Message
    fields = '__all__'
    success_url = '/'


class UserBlogListView(ListView):
    model = Post
    context_object_name = 'posts'
    paginate_by = 1
    template_name = 'blog/post_list1.html'


    def get_queryset(self):
        # این متد فقط پست‌هایی را برمی‌گرداند که نویسنده‌اش کاربر فعلی باشد
        return Post.objects.filter(author=self.request.user)



class UpdateMassageView(UpdateView):
    model = Post
    fields = ('title','category','body','image')
    template_name_suffix = '_update_form'
    success_url = '/'

    def get_queryset(self):
        # این متد فقط پست‌هایی را برمی‌گرداند که نویسنده‌اش کاربر فعلی باشد
        return Post.objects.filter(author=self.request.user)
    
class DeletePostView(DeleteView):
    model = Post
    success_url = '/'





def like(request , slug , pk):
    if request.user.is_authenticated:
        try:
            like = Like.objects.get(post__slug=slug , user_id=request.user.id)
            like.delete()
            return JsonResponse({'response':"unliked"})
        except:
            Like.objects.create(post_id=pk , user_id = request.user.id)
            return JsonResponse({'response':"liked"})

     

   

    
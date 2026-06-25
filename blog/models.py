from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from django.urls import reverse
from django.utils.text import slugify
from django.utils.html import format_html
# Create your models here.



class Category(models.Model):
    title = models.CharField(max_length=100 , verbose_name="عنوان")
    created = models.DateTimeField(auto_now_add=True , verbose_name="ساخته شده در") 
    
    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = "دسته بندی"
        verbose_name_plural = "دسته بندی ها"




class Post(models.Model):
    author = models.ForeignKey(User , on_delete=models.CASCADE , verbose_name="نویسنده")
    title = models.CharField(max_length=70 , verbose_name="عنوان")
    category = models.ManyToManyField(Category , related_name='posts' , verbose_name="دسته بندی")
    body = models.TextField(verbose_name="متن")
    image = models.ImageField(upload_to='images/posts' , verbose_name="تصویر")
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True  )
    slug = models.SlugField(blank=True , unique=True)
    
    class Meta:
        ordering = ('-created',)
        verbose_name = "پست"
        verbose_name_plural = "پست ها"
   

    def get_absolute_url(self):
        return reverse('blog:post_detail' , kwargs={'slug' : self.slug})
    

    def show_image(self):
        if self.image :
            return format_html('<img src="{}" alt="" width="60px" height="50px">', self.image.url)
        else :
            return format_html('<h3>تصویری وجود ندارد</h3>')

    def save(self, force_insert =False, force_update = False, using = None, update_fields = None):
        self.slug = slugify(self.title)
        super(Post , self).save()



    def __str__(self):
        return f"{self.title} - {self.body[:30]}"
    


class Comment(models.Model):
    article = models.ForeignKey(Post , on_delete=models.CASCADE , related_name='comments' , verbose_name="مقاله")

    parent = models.ForeignKey('self' , on_delete=models.CASCADE , related_name="replies" , blank=True , null=True , verbose_name="پرنت")


    user = models.ForeignKey( User , on_delete=models.CASCADE, related_name='comments', verbose_name="کاربر")
    body = models.TextField(verbose_name="متن")
    created_at = models.DateTimeField(auto_now_add=True)



    def __str__(self):
        return self.body[:50]
    

    class Meta:
        verbose_name = "نظر"
        verbose_name_plural = "نظر ها"
    



class Message(models.Model):
    title = models.CharField(max_length=100 , verbose_name="عنوان")
    text = models.TextField(verbose_name="متن")
    email =models.EmailField(verbose_name="ایمیل")
    created_at = models.DateTimeField(auto_now_add=True)



    def __str__(self):
        return self.title
    


    class Meta:
        verbose_name = "پیام"
        verbose_name_plural = "پیام ها"


class Like(models.Model):
    user = models.ForeignKey(User , on_delete=models.CASCADE , related_name='likes' , verbose_name="لایک ها")
    post = models.ForeignKey(Post , on_delete=models.CASCADE , related_name="likes" , verbose_name="پست")
    

    def __str__(self):
        return f"{self.user.username} - {self.post.title}"
    

    class Meta:
        verbose_name = "لایک"
        verbose_name_plural = "لایک ها"
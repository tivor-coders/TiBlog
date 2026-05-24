from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from django.urls import reverse
from django.utils.text import slugify
# Create your models here.



class Category(models.Model):
    title = models.CharField(max_length=100)
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title




class Post(models.Model):
    author = models.ForeignKey(User , on_delete=models.CASCADE)
    title = models.CharField(max_length=70)
    category = models.ManyToManyField(Category)
    body = models.TextField()
    image = models.ImageField(upload_to='images/posts')
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True  )
    slug = models.SlugField(blank=True , unique=True)
    

   

    def get_absolute_url(self):
        return reverse('blog:post_detail' , kwargs={'slug' : self.slug})
    

    def save(self, force_insert =False, force_update = False, using = None, update_fields = None):
        self.slug = slugify(self.title)
        super(Post , self).save()

    def __str__(self):
        return f"{self.title} - {self.body[:30]}"
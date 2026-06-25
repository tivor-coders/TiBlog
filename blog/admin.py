from django.contrib import admin
from . import models




class CommentInLine(admin.TabularInline):
    model = models.Comment

@admin.register(models.Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('title', 'created')
    search_fields = ('title',)


@admin.register(models.Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'created', 'updated' , 'show_image')
    inlines = (CommentInLine ,)
    list_filter = ('created', 'updated')
    search_fields = ('title', 'body', 'author__username')
    date_hierarchy = 'created'
    ordering = ('-created',)


@admin.register(models.Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('user', 'article', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('body', 'user__username')
    date_hierarchy = 'created_at'
    ordering = ('-created_at',)


@admin.register(models.Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('title', 'email', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('title', 'text', 'email')
    date_hierarchy = 'created_at'
    ordering = ('-created_at',)


@admin.register(models.Like)
class LikeAdmin(admin.ModelAdmin):
    list_display = ('__str__',)


from django.contrib import admin
from .models import Category, Post, Comment

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_at']
    search_fields = ['name']
    ordering = ['name']

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'category', 'published', 'created_at', 'updated_at', 'media_preview']
    list_filter = ['published', 'category', 'created_at']
    search_fields = ['title', 'content']
    list_editable = ['published', 'category']
    date_hierarchy = 'created_at'
    ordering = ['-created_at']
    readonly_fields = ['media_preview']
    
    def media_preview(self, obj):
        if obj.featured_image:
            return f'<img src="{obj.featured_image.url}" width="100" height="100" style="object-fit: cover;" />'
        elif obj.featured_video:
            return f'<video width="100" height="100" controls><source src="{obj.featured_video.url}" type="video/mp4"></video>'
        return "No media"
    media_preview.short_description = 'Media Preview'
    media_preview.allow_tags = True
    
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser:
            return qs
        return qs.filter(author=request.user)

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['author', 'post', 'approved', 'created_at']
    list_filter = ['approved', 'created_at']
    search_fields = ['author', 'content', 'post__title']
    list_editable = ['approved']
    ordering = ['-created_at']
    actions = ['approve_comments']
    
    def approve_comments(self, request, queryset):
        queryset.update(approved=True)
    approve_comments.short_description = "Approve selected comments"

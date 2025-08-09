from django.contrib import admin
from .models import Blog, BlogTag, BlogTagRelation

# Register your models here.

@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'category', 'views', 'is_published', 'published_date')
    list_filter = ('is_published', 'category', 'published_date', 'author')
    search_fields = ('title', 'content', 'author')
    readonly_fields = ('views', 'created_at', 'updated_at')
    fieldsets = (
        ('基本信息', {
            'fields': ('title', 'excerpt', 'content')
        }),
        ('图片', {
            'fields': ('banner', 'featured_image')
        }),
        ('作者信息', {
            'fields': ('author', 'author_bio')
        }),
        ('分类和发布', {
            'fields': ('category', 'is_published', 'published_date')
        }),
        ('统计信息', {
            'fields': ('views', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    date_hierarchy = 'published_date'
    ordering = ('-published_date',)

@admin.register(BlogTag)
class BlogTagAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    search_fields = ('name',)
    ordering = ('name',)

@admin.register(BlogTagRelation)
class BlogTagRelationAdmin(admin.ModelAdmin):
    list_display = ('blog', 'tag', 'created_at')
    list_filter = ('tag', 'created_at')
    autocomplete_fields = ('blog', 'tag')

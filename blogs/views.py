from django.shortcuts import render, get_object_or_404
from django.http import Http404
from .models import Blog, BlogTag, BlogTagRelation

# Create your views here.
def blog(request):
    """博客列表页面"""
    blogs = Blog.objects.filter(is_published=True).order_by('-published_date')
    context = {
        'blogs': blogs,
    }
    return render(request, 'blog.html', context)

def single_blog(request, blog_id):
    """单一博客页面"""
    try:
        blog = get_object_or_404(Blog, id=blog_id, is_published=True)
        
        # 增加浏览量
        blog.views += 1
        blog.save(update_fields=['views'])
        
        # 获取博客的标签
        blog_tag_relations = BlogTagRelation.objects.filter(blog=blog).select_related('tag')
        blog_tags = [relation.tag for relation in blog_tag_relations]
        
        # 获取相关文章（同分类或有相同标签的其他文章）
        related_blogs = Blog.objects.filter(
            category=blog.category, 
            is_published=True
        ).exclude(id=blog.id)[:5]
        
        # 如果同分类的文章不够5篇，补充有相同标签的文章
        if len(related_blogs) < 5 and blog_tags:
            tag_ids = [tag.id for tag in blog_tags]
            tag_related_blogs = Blog.objects.filter(
                tags__tag__id__in=tag_ids,
                is_published=True
            ).exclude(id=blog.id).distinct()[:5-len(related_blogs)]
            
            related_blogs = list(related_blogs) + list(tag_related_blogs)
        
        context = {
            'blog': blog,
            'blog_tags': blog_tags,
            'related_blogs': related_blogs,
        }
        return render(request, 'single-blog.html', context)
    except Blog.DoesNotExist:
        raise Http404("博客文章不存在")
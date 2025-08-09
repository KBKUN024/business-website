from django.db import models
from django.utils import timezone


# Create your models here.
class Blog(models.Model):
    id = models.AutoField(primary_key=True)
    title = models.CharField("标题", max_length=200, help_text="博客标题")
    excerpt = models.TextField("摘要", max_length=300, help_text="博客摘要", blank=True)
    content = models.TextField("内容", help_text="博客正文内容")
    banner = models.ImageField("背景图", help_text="博客封面图", upload_to="blog", blank=True)
    featured_image = models.ImageField("特色图片", help_text="文章特色图片", upload_to="blog", blank=True)
    author = models.CharField("作者", max_length=100, default="管理员")
    author_bio = models.TextField("作者简介", max_length=500, blank=True)
    category = models.CharField("分类", max_length=50, default="默认分类")
    views = models.PositiveIntegerField("阅读量", default=0)
    published_date = models.DateTimeField("发布时间", default=timezone.now)
    created_at = models.DateTimeField("创建时间", auto_now_add=True)
    updated_at = models.DateTimeField("更新时间", auto_now=True)
    is_published = models.BooleanField("是否发布", default=True)

    class Meta:
        db_table = "blog"
        verbose_name = "博客管理"
        verbose_name_plural = "博客管理"
        ordering = ['-published_date']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return f'/blog/{self.id}/'


class BlogTag(models.Model):
    name = models.CharField("标签名", max_length=50, unique=True)
    created_at = models.DateTimeField("创建时间", auto_now_add=True)

    class Meta:
        db_table = "blog_tag"
        verbose_name = "博客标签"
        verbose_name_plural = "博客标签"

    def __str__(self):
        return self.name


class BlogTagRelation(models.Model):
    blog = models.ForeignKey(Blog, on_delete=models.CASCADE, related_name='tags')
    tag = models.ForeignKey(BlogTag, on_delete=models.CASCADE)
    created_at = models.DateTimeField("创建时间", auto_now_add=True)

    class Meta:
        db_table = "blog_tag_relation"
        unique_together = ('blog', 'tag')
        verbose_name = "博客标签关系"
        verbose_name_plural = "博客标签关系"

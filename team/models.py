from django.db import models


# Create your models here.
class Team(models.Model):
    id = models.AutoField(primary_key=True)
    avatar = models.ImageField("头像", upload_to="team", help_text="最佳尺寸: 80x80")
    name = models.CharField("用户名", null=False, max_length=100)
    description = models.CharField("个人简介", max_length=200,help_text='请在这里填写个人简介')
    position = models.CharField("职位", max_length=100)

    class Meta:
        db_table = "team"
        verbose_name = "团队管理"
        verbose_name_plural = "团队管理"

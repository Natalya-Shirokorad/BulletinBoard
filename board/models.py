from django.db import models
from django.contrib.auth.models import User, AbstractUser
from django.urls import reverse
from ckeditor_uploader.fields import RichTextUploadingField

class User(AbstractUser):
    code = models.CharField(max_length=7, unique=True)

class Category(models.Model):
    name = models.CharField(max_length=200, verbose_name="Категория")

    def __str__(self):
        return self.name


class Post(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Пользователь")
    title = models.CharField(max_length = 200, verbose_name="Заголовок")
    content = RichTextUploadingField()
    data = models.DateField(auto_now_add=True, verbose_name="Дата создания объявления")
    category = models.ForeignKey(Category, on_delete=models.CASCADE)


    def get_absolute_url(self):
        return reverse('post_detail', kwargs={'pk': self.pk})

    def __str__(self):
        return self.title

class Reply(models.Model):
    content = models.CharField(max_length = 1000, verbose_name="Комментарии")
    post = models.ForeignKey(Post, on_delete=models.CASCADE, verbose_name="Комментарий к объявлению")
    data = models.DateField(auto_now_add=True, verbose_name="Дата создания комментария")
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    status = models.BooleanField(default=False)


    def __str__(self):
        return f'Комментарий от {self.user.username} к объявлению "{self.post.title}".   {self.reply.data}'




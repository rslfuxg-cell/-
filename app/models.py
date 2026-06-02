from django.db import models



class Category(models.Model):
    category=models.CharField(max_length=100)

    def __str__(self):
        return self.category

class News(models.Model):
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='news_images/')  
    description = models.TextField()
    date_publication = models.DateTimeField(auto_now_add=True)
    author = models.CharField(max_length=100)     
    category = models.ManyToManyField(Category)
    def __str__(self):
        return self.title

class Meta:
    permissions = [
        ("can_edit_news", "Can edit news"),
        ("can_delete_news", "Can delete news"),
    ]
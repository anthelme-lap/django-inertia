from django.db import models

class BlogCategories(models.Model):
    id = models.AutoField(primary_key=True, editable=False)
    title = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Blog Categorie"
        verbose_name_plural = "Blog Categories"
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['title']),
        ]

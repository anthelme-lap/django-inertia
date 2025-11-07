from django.db import models

# Create your models here.
class Partners(models.Model):
    id = models.AutoField(primary_key=True, editable=False)
    name = models.CharField(max_length=200)
    website = models.URLField(max_length=200, null=True, blank=True)
    logo = models.ImageField(upload_to='partner_logos/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Partner"
        verbose_name_plural = "Partners"
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['name']),
        ]
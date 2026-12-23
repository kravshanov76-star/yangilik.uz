from django.conf import settings
from django.db import models

class NewsModel(models.Model):
    CATEGORY_CHOICES = [
        ('ozbekiston', "O'zbekiston"),
        ('jahon', 'Jahon'),
        ('iqtisodiyot', 'Iqtisodiyot'),
        ('sport', 'Sport'),
        ('texnologiya', 'Texnologiya'),
        ('madaniyat', 'Madaniyat'),
    ]

    title = models.CharField(max_length=150)
    body = models.TextField()
    image = models.ImageField(upload_to='yangiliklar/', blank=True, null=True)
    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES,
        default='ozbekiston',
    )
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='yangiliklar',
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title
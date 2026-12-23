from django.db import models
from django.utils import timezone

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
    image = models.ImageField(upload_to='news/', blank=True, null=True)
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default='ozbekiston')
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title
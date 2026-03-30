from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    USER_TYPE_CHOICES = (
        ('customer', 'Customer'),
        ('professional', 'Professional'),
    )
    
    user_type = models.CharField(max_length=20, choices=USER_TYPE_CHOICES, default='customer')
    phone = models.CharField(max_length=15, blank=True)
    address = models.TextField(blank=True)
    profile_picture = models.ImageField(upload_to='profile_pics/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.username} ({self.get_user_type_display()})"

class ProfessionalProfile(models.Model):
    CATEGORY_CHOICES = (
        ('electrician', 'Electrician'),
        ('plumber', 'Plumber'),
        ('medical', 'Medical Professional'),
        ('catering', 'Catering Service'),
        ('travel', 'Travel/Tour Guide'),
        ('other', 'Other'),
    )
    
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='professional_profile')
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    business_name = models.CharField(max_length=200)
    description = models.TextField()
    years_experience = models.IntegerField(default=0)
    hourly_rate = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    is_verified = models.BooleanField(default=False)
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.00)
    total_reviews = models.IntegerField(default=0)
    available = models.BooleanField(default=True)
    
    def __str__(self):
        return f"{self.business_name} - {self.get_category_display()}"

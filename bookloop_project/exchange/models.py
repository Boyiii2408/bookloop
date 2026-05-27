from django.db import models
from django.contrib.auth.models import User

class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

class Listing(BaseModel):
    CONDITION_CHOICES = [
        ('NEW', 'New'),
        ('LIKE_NEW', 'Like New'),
        ('GOOD', 'Good'),
        ('FAIR', 'Fair'),
        ('POOR', 'Poor'),
    ]

    title = models.CharField(max_length=255, verbose_name="Book Title")
    author = models.CharField(max_length=255, verbose_name="Author")
    course_code = models.CharField(max_length=50, verbose_name="Course Code")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Price")
    condition = models.CharField(max_length=20, choices=CONDITION_CHOICES, default='GOOD', verbose_name="Condition")
    description = models.TextField(blank=True, null=True, verbose_name="Description")
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='listings', verbose_name="Seller")
    is_active = models.BooleanField(default=True, verbose_name="Active Status")

    def __str__(self):
        return f"{self.title} ({self.course_code}) - {self.price}"

class Request(BaseModel):
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('ACCEPTED', 'Accepted'),
        ('DECLINED', 'Declined'),
    ]

    listing = models.ForeignKey(Listing, on_delete=models.CASCADE, related_name='requests', verbose_name="Listing")
    requester = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_requests', verbose_name="Buyer")
    message = models.TextField(verbose_name="Message to Seller")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING', verbose_name="Status")

    def __str__(self):
        return f"Interest by {self.requester.username} on '{self.listing.title}' ({self.status})"

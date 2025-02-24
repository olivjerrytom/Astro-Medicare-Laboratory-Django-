from django.db import models

class TestBooking(models.Model):
    name = models.CharField(max_length=100)
    date = models.DateField()
    test_type = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.name} - {self.test_type}"

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)

    def __str__(self):
        return f"{self.name} ({self.email})"

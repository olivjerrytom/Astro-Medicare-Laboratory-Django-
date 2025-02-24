from django.contrib import admin
from .models import TestBooking , ContactMessage # Import your model(s)

admin.site.register(TestBooking)  # Register the model(s)
admin.site.register(ContactMessage)  # Register the model(s)
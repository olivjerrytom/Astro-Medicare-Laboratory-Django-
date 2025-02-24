from django.shortcuts import render, redirect
from django.contrib import messages
from .models import TestBooking , ContactMessage # Make sure this matches your model name

def index_view(request):
    return render(request, 'index.html')
def appointment_view(request):
    if request.method == 'POST':
        # Retrieve data from the form (input "name" attributes must match)
        name = request.POST.get('name')
        date = request.POST.get('date')
        test_type = request.POST.get('test_type')
        
        # Optional: Validate data (ensure no field is empty)
        if not name or not date or not test_type:
            context = {'error': 'All fields are required.'}
            return render(request, 'appointment.html', context)
        
        # Save the appointment in the database
        TestBooking.objects.create(
            name=name,
            date=date,
            test_type=test_type
        )
        # Redirect to the success page
        return redirect('appointment_success')
    
    # For GET requests, simply render the form
    return render(request, 'appointment.html')

def appointment_success_view(request):
    return render(request, 'appointment_success.html')

def test_results_view(request):
    return render(request, 'test-results.html')

def test_results_view_after_login(request):
    return render(request, 'testresult.html')


def contact_view(request):
    if request.method == 'POST':
        # Retrieve form data
        name = request.POST.get('name')
        email = request.POST.get('email')
        message_text = request.POST.get('message')

        # Basic validation (ensure all fields are provided)
        if not name or not email or not message_text:
            messages.error(request, "All fields are required.")
            return render(request, 'contact.html')
        
        # Save the message in the database
        ContactMessage.objects.create(
            name=name,
            email=email,
            message=message_text
        )
        
        # Redirect to a success page
        return redirect('contact_success')
    
    # For GET requests, simply render the contact form
    return render(request, 'contact.html')

def contact_success_view(request):
    # Render a template that immediately shows an alert and redirects to the index page
    return render(request, 'contact_success.html')

def login_view(request):
    return render(request, 'login.html')

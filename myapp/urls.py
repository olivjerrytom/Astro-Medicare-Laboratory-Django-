# myapp/urls.py
from django.urls import path
from .views import index_view, appointment_view, test_results_view, contact_view, login_view, appointment_success_view, test_results_view_after_login, contact_success_view

urlpatterns = [
    path('', index_view, name='index'),  # or path('home/', index_view, ...)
    path('appointment/', appointment_view, name='appointment'),
    path('appointment/success/', appointment_success_view, name='appointment_success'),
    path('test-results/', test_results_view, name='test-results'),
    path('test-results/after-login/', test_results_view_after_login, name='test-results-after-login'),
    path('contact/', contact_view, name='contact'),
    path('contact/success/', contact_success_view, name='contact_success'),

    path('login/', login_view, name='login'),
]

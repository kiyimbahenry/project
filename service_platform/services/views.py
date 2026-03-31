from django.shortcuts import render

def landing_page(request):
    # Change from 'services/landing_page.html' to 'services/landing.html'
    return render(request, 'services/landing.html')

def dashboard(request):
    return render(request, 'services/dashboard.html')

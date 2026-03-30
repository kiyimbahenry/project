from django.shortcuts import render
from accounts.models import ProfessionalProfile

def home(request):
    featured_professionals = ProfessionalProfile.objects.filter(is_verified=True, available=True)[:6]
    return render(request, 'services/home.html', {
        'featured_professionals': featured_professionals
    })

def search_professionals(request):
    # Placeholder view
    return render(request, 'services/search.html')

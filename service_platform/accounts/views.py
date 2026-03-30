from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Count, Q
from services.models import Service
from .models import ProfessionalProfile

@login_required
def dashboard(request):
    context = {}
    
    if request.user.user_type == 'customer':
        # Customer dashboard
        services = Service.objects.filter(customer=request.user)
        context['total_services'] = services.count()
        context['pending_services'] = services.filter(status='pending').count()
        context['completed_services'] = services.filter(status='completed').count()
        context['recent_services'] = services.order_by('-created_at')[:5]
        context['rating'] = None
        
    else:
        # Professional dashboard
        try:
            professional = request.user.professional_profile
            services = Service.objects.filter(professional=professional)
            context['total_services'] = services.count()
            context['pending_services'] = services.filter(status='pending').count()
            context['completed_services'] = services.filter(status='completed').count()
            context['recent_services'] = services.order_by('-created_at')[:5]
            context['rating'] = professional.rating
            context['professional_profile'] = professional
        except ProfessionalProfile.DoesNotExist:
            messages.warning(request, 'Please complete your professional profile.')
            return redirect('edit_profile')
    
    return render(request, 'accounts/dashboard.html', context)

@login_required
def edit_profile(request):
    if request.method == 'POST' and request.user.user_type == 'professional':
        try:
            professional = request.user.professional_profile
            professional.business_name = request.POST.get('business_name', professional.business_name)
            professional.description = request.POST.get('description', professional.description)
            professional.hourly_rate = request.POST.get('hourly_rate', professional.hourly_rate)
            professional.available = request.POST.get('available') == 'true'
            professional.save()
            messages.success(request, 'Profile updated successfully!')
        except ProfessionalProfile.DoesNotExist:
            messages.error(request, 'Professional profile not found.')
    
    return redirect('dashboard')

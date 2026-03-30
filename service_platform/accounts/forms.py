from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser, ProfessionalProfile

class CustomerRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    phone = forms.CharField(max_length=15)
    address = forms.CharField(widget=forms.Textarea)
    
    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'password1', 'password2', 'phone', 'address']
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.user_type = 'customer'
        if commit:
            user.save()
        return user

class ProfessionalRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    phone = forms.CharField(max_length=15)
    address = forms.CharField(widget=forms.Textarea)
    category = forms.ChoiceField(choices=ProfessionalProfile.CATEGORY_CHOICES)
    business_name = forms.CharField(max_length=200)
    description = forms.CharField(widget=forms.Textarea)
    years_experience = forms.IntegerField()
    hourly_rate = forms.DecimalField(max_digits=10, decimal_places=2, required=False)
    
    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'password1', 'password2', 'phone', 'address']
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.user_type = 'professional'
        if commit:
            user.save()
            ProfessionalProfile.objects.create(
                user=user,
                category=self.cleaned_data['category'],
                business_name=self.cleaned_data['business_name'],
                description=self.cleaned_data['description'],
                years_experience=self.cleaned_data['years_experience'],
                hourly_rate=self.cleaned_data['hourly_rate']
            )
        return user

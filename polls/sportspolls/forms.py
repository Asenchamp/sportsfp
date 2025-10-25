from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Sport, Userpreferences

class CustomUserCreationForm(UserCreationForm):

    default_sport = forms.ModelChoiceField(
        queryset= Sport.objects.all(),
        empty_label = "Select a sport",
        required = True,
        help_text = "Select your preferred default sport"
    )
    
    class Meta:
        model = User
        fields = ['username','email','password1', 'password2', 'default_sport']

    def save(self, commit=True):
        user = super().save(commit=False)
        if commit:
            user.save()
            Userpreferences.objects.create(
                user = user,
                default_sport = self.cleaned_data['default_sport']
            )
        return user
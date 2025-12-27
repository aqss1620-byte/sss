from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User

class RainbowUserCreationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            self.fields[field].widget.attrs.update({
                'class': 'w-full p-2 mb-4 bg-transparent border-2 border-white rounded rainbow-input text-white placeholder-gray-400 focus:outline-none focus:border-yellow-400',
                'placeholder': f'Enter {field}...'
            })

class RainbowAuthenticationForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            self.fields[field].widget.attrs.update({
                'class': 'w-full p-2 mb-4 bg-transparent border-2 border-white rounded rainbow-input text-white placeholder-gray-400 focus:outline-none focus:border-yellow-400',
                'placeholder': f'Enter {field}...'
            })

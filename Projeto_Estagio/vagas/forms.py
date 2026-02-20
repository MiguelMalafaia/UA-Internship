from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError

class CandidatoSignUpForm(UserCreationForm):
    email = forms.EmailField(required=True, help_text="Deve ser um email @ua.pt")

    class Meta(UserCreationForm.Meta):
        model = User
        fields = UserCreationForm.Meta.fields + ('email',)

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if not email.endswith('@ua.pt'):
            raise ValidationError("Apenas são permitidos emails da Universidade de Aveiro (@ua.pt).")
        if User.objects.filter(email=email).exists():
            raise ValidationError("Este email já está registado.")
        return email
from django import forms
from django.contrib.auth.forms import UserCreationForm, PasswordChangeForm
from .models import CustomUser, Vaga, PedidoRegistoEmpresa

# 1. Formulário para Candidatos (Alunos)
class CandidatoSignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta(UserCreationForm.Meta):
        model = CustomUser
        fields = ('first_name','last_name','username', 'email')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.tipo = 'candidato'
        if commit:
            user.save()
        return user

# 2. Formulário para Pedido de Empresa
class EmpresaSignUpForm(forms.ModelForm):
    class Meta:
        model = PedidoRegistoEmpresa
        fields = ['nome_empresa', 'nif', 'email_contacto', 'codigo_certidao']

# 3. Formulário para Publicar Vagas
class VagaForm(forms.ModelForm):
    class Meta:
        model = Vaga
        fields = [
            'titulo', 'tipo', 'regime', 'localizacao', 
            'descricao', 'contacto', 'data_inicio', 'data_fim'
        ]
        widgets = {
            'data_inicio': forms.DateInput(attrs={'type': 'date'}),
            'data_fim': forms.DateInput(attrs={'type': 'date'}),
        }

# 4. Formulário para Alterar Password
class CustomPasswordChangeForm(PasswordChangeForm):
    def clean_new_password1(self):
        old_password = self.cleaned_data.get('old_password')
        new_password = self.cleaned_data.get('new_password1')
        
        if old_password and new_password and old_password == new_password:
            raise forms.ValidationError("A nova password não pode ser igual à antiga.")
        
        return new_password
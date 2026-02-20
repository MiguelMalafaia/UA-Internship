from django.shortcuts import render, get_object_or_404
from .models import Vaga
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from .forms import CandidatoSignUpForm

def lista_vagas(request):
    # Começamos com todas as vagas ordenadas pela data mais recente
    vagas = Vaga.objects.all().order_by('-data_publicacao')

    # Captura dos parâmetros da URL (enviados pelo formulário GET)
    search = request.GET.get('search')
    tipo = request.GET.get('tipo')
    regime = request.GET.get('regime')

    # 1. Filtro de Texto (Pesquisa por título ou empresa)
    if search:
        vagas = vagas.filter(titulo__icontains=search) | vagas.filter(empresa__icontains=search)

    # 2. Filtro de Tipo (curricular, verao, profissional)
    if tipo:
        vagas = vagas.filter(tipo=tipo)

    # 3. Filtro de Regime (presencial, hibrido, remoto)
    if regime:
        vagas = vagas.filter(regime=regime)

    return render(request, 'vagas/lista.html', {'vagas': vagas})

def detalhe_vaga(request, vaga_id):
    # Procura a vaga pelo ID ou retorna erro 404 se não existir
    vaga = get_object_or_404(Vaga, id=vaga_id)
    return render(request, 'vagas/detalhe.html', {'vaga': vaga})

def sobre_nos(request):
    # Renderiza a página sobre o curso
    return render(request, 'vagas/sobre.html')

# 1. Página de escolha (os dois botões)
def signup_view(request):
    return render(request, 'registration/signup.html')

# 2. Registo de Candidato
def signup_user(request):
    if request.method == 'POST':
        form = CandidatoSignUpForm(request.POST) # Usa o form personalizado
        if form.is_valid():
            user = form.save()
            # Opcional: podes definir o email aqui também se quiseres garantir
            user.email = form.cleaned_data.get('email')
            user.save()
            messages.success(request, f"Conta UA criada para {user.username}!")
            return redirect('login')
    else:
        form = CandidatoSignUpForm()
    return render(request, 'registration/signup/user.html', {'form': form})

# 3. Registo de Empresa
def signup_empresa(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST) # Nota: No futuro podes usar um form personalizado aqui
        if form.is_valid():
            form.save()
            messages.success(request, "Conta de Empresa criada com sucesso!")
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'registration/signup/empresa.html', {'form': form})
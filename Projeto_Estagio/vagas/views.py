from django.shortcuts import render, get_object_or_404
from .models import Vaga
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages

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

def signup_view(request):
    
    if request.method == 'POST': #Verifica se o utilizador clicou no botão para enviar os dados. Se sim, validamos e guardamos o novo utilizador com form.save().
        form = UserCreationForm(request.POST) #formulário padrão do Django que já traz campos de utilizador, password e confirmação de password.
        if form.is_valid():
            form.save()
            messages.success(request, "Conta criada com sucesso! Já pode entrar.")#
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})
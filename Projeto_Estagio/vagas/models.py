from django.db import models
from django.utils.text import slugify
from django.contrib.auth.models import AbstractUser
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.utils.crypto import get_random_string

class Vaga(models.Model):
    TIPO_CHOICES = [
        ('curricular', 'Curricular'),
        ('verao', 'Verão'),
        ('profissional', 'Profissional'),
    ]
    
    REGIME_CHOICES = [
        ('presencial', 'Presencial'),
        ('hibrido', 'Híbrido'),
        ('remoto', 'Remoto'),
    ]

    # Mantemos apenas uma definição para cada (a de maior tamanho)
    titulo = models.CharField(max_length=200)
    empresa = models.CharField(max_length=100)
    
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES, default='curricular')
    regime = models.CharField(max_length=20, choices=REGIME_CHOICES, default='presencial')
    logo = models.ImageField(upload_to='logos/', null=True, blank=True)
    descricao = models.TextField()
    contacto = models.EmailField()
    data_publicacao = models.DateTimeField(auto_now_add=True)
    localizacao = models.CharField(max_length=255, default="Aveiro, Portugal")
    data_inicio = models.DateField(null=True, blank=True)
    data_fim = models.DateField(null=True, blank=True)

    # Slug configurado para ser preenchido gradualmente
    slug = models.SlugField(max_length=255, unique=False, null=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.titulo)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.titulo} - {self.empresa}"

class CustomUser(AbstractUser):
    TIPO_CHOICES = [
        ('candidato', 'Candidato'),
        ('empresa', 'Empresa'),
    ]
    tipo = models.CharField(max_length=10, choices=TIPO_CHOICES, default='candidato')

class PedidoRegistoEmpresa(models.Model):
    nome_empresa = models.CharField(max_length=200)
    nif = models.CharField(max_length=9)
    email_contacto = models.EmailField()
    codigo_certidao = models.CharField(max_length=20)
    data_pedido = models.DateTimeField(auto_now_add=True)
    processado = models.BooleanField(default=False)

    def __str__(self):
        return self.nome_empresa

@receiver(post_save, sender=PedidoRegistoEmpresa)
def criar_utilizador_empresa(sender, instance, created, **kwargs):
    # Só agimos se o pedido for marcado como processado e o user ainda não existir
    if instance.processado:
        user_exists = CustomUser.objects.filter(email=instance.email_contacto).exists()
        
        if not user_exists:
            # Gerar uma password temporária aleatória
            password_temporaria = get_random_string(10)
            
            # Criar o CustomUser com tipo 'empresa'
            novo_user = CustomUser.objects.create_user(
                username=instance.nome_empresa.replace(" ", "_").lower(),
                email=instance.email_contacto,
                password=password_temporaria,
                tipo='empresa'
            )
            
            # No futuro, aqui podes disparar um email para a empresa
            print(f"CONTA CRIADA: User {novo_user.username} | Pass: {password_temporaria}")


class VagaFavorita(models.Model):
    utilizador = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    vaga = models.ForeignKey(Vaga, on_delete=models.CASCADE)
    data_adicionada = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('utilizador', 'vaga')  # Evita duplicados
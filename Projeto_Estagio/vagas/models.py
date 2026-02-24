from django.db import models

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

    titulo = models.CharField(max_length=100)
    empresa = models.CharField(max_length=100)
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES, default='curricular')
    regime = models.CharField(max_length=20, choices=REGIME_CHOICES, default='presencial')
    titulo = models.CharField(max_length=200)
    empresa = models.CharField(max_length=100)
    logo = models.ImageField(upload_to='logos/', null=True, blank=True)
    descricao = models.TextField()
    contacto = models.EmailField()
    data_publicacao = models.DateTimeField(auto_now_add=True)
    localizacao = models.CharField(max_length=255, default="Aveiro, Portugal")
    data_inicio = models.DateField(null=True, blank=True)
    data_fim = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.titulo} - {self.empresa}"
    
class PedidoRegistoEmpresa(models.Model):
    nome_empresa = models.CharField(max_length=200)
    nif = models.CharField(max_length=9)
    email_contacto = models.EmailField()
    codigo_certidao = models.CharField(max_length=20)
    data_pedido = models.DateTimeField(auto_now_add=True)
    processado = models.BooleanField(default=False) # Para saberes quais já resolveste

    def __str__(self):
        return self.nome_empresa
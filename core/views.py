from django.http import HttpResponse
from rest_framework import viewsets
from .models import Categoria, Status, Unidade, Sala, Bem
from .serializers import CategoriaSerializer, StatusSerializer, UnidadeSerializer, SalaSerializer, BemSerializer


class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer


class StatusViewSet(viewsets.ModelViewSet):
    queryset = Status.objects.all()
    serializer_class = StatusSerializer


class UnidadeViewSet(viewsets.ModelViewSet):
    queryset = Unidade.objects.all()
    serializer_class = UnidadeSerializer


class SalaViewSet(viewsets.ModelViewSet):
    queryset = Sala.objects.all()
    serializer_class = SalaSerializer


class BemViewSet(viewsets.ModelViewSet):
    queryset = Bem.objects.all()
    serializer_class = BemSerializer

def home(request):
    return HttpResponse("""
        <h1>Patri-Tech API</h1>
        <p>Bem-vindo ao backend do Estudo Dirigido 008 🚀</p>
        <p>Acesse a documentação da API em: <a href='/docs/swagger/'>Swagger</a></p>
        <p>Ou versão Redoc: <a href='/docs/redoc/'>Redoc</a></p>
    """)


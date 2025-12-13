from django.urls import path, include
from rest_framework import routers
from core.views import CategoriaViewSet, StatusViewSet, UnidadeViewSet, SalaViewSet, BemViewSet

router = routers.DefaultRouter()
router.register('categorias', CategoriaViewSet)
router.register('status', StatusViewSet)
router.register('unidades', UnidadeViewSet)
router.register('salas', SalaViewSet)
router.register('bens', BemViewSet)

urlpatterns = [
    path('', include(router.urls)),
]

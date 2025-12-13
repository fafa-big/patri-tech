from django.contrib import admin
from .models import Categoria, Status, Unidade, Sala, Bem

admin.site.register(Categoria)
admin.site.register(Status)
admin.site.register(Unidade)
admin.site.register(Sala)
admin.site.register(Bem)

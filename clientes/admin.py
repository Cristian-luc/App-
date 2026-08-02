from django.contrib import admin
from .models import cliente, Aparelho, Defeito, Contato

admin.site.register(cliente)
admin.site.register(Aparelho)
admin.site.register(Defeito)
admin.site.register(Contato)

from django.contrib import admin
from .models import Kabkota
from .models import Provinsi
from .models import Kecamatan

#adminprovinsi
@admin.register(Provinsi)
class ProvinsiAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'alt_name',
                    'latitude', 'longitude')
    search_fields = ('id', 'name', 'alt_name')
    ordering = ('id',)

#adminkabkota
@admin.register(Kabkota)
class KabkotaAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'province')

#adminkecamatan
@admin.register(Kecamatan)
class KecamatanAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'regency')
    search_fields = ('id', 'name')
    ordering = ('id',)



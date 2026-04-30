from django.contrib import admin
from .models import Usuario, Cancion, Playlist, PlaylistCancion, Recomendacion

admin.site.register(Usuario)
admin.site.register(Cancion)
admin.site.register(Playlist)
admin.site.register(PlaylistCancion)
admin.site.register(Recomendacion)
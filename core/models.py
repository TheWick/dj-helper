from django.db import models


class Usuario(models.Model):
    nombre_dj = models.CharField(max_length=100)
    correo = models.EmailField(max_length=150)
    nivel = models.CharField(max_length=50)

    class Meta:
        db_table = 'usuarios'

    def __str__(self):
        return self.nombre_dj


class Cancion(models.Model):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    titulo = models.CharField(max_length=150)
    artista = models.CharField(max_length=150)
    genero = models.CharField(max_length=80)
    bpm = models.IntegerField()
    energia = models.CharField(max_length=50)

    class Meta:
        db_table = 'canciones'

    def __str__(self):
        return self.titulo


class Playlist(models.Model):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField(blank=True, null=True)

    class Meta:
        db_table = 'playlists'

    def __str__(self):
        return self.nombre


class PlaylistCancion(models.Model):
    playlist = models.ForeignKey(Playlist, on_delete=models.CASCADE)
    cancion = models.ForeignKey(Cancion, on_delete=models.CASCADE)

    class Meta:
        db_table = 'playlist_canciones'

    def __str__(self):
        return f'{self.playlist} - {self.cancion}'


class Recomendacion(models.Model):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    cancion_actual = models.ForeignKey(Cancion, on_delete=models.CASCADE, related_name='cancion_actual')
    cancion_recomendada = models.ForeignKey(Cancion, on_delete=models.CASCADE, related_name='cancion_recomendada')
    porcentaje_compatibilidad = models.IntegerField()
    motivo = models.TextField(blank=True, null=True)

    class Meta:
        db_table = 'recomendaciones'

    def __str__(self):
        return f'{self.cancion_actual} recomienda {self.cancion_recomendada}'
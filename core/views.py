from django.shortcuts import render, get_object_or_404
from .models import Cancion


def inicio(request):
    bpm_min = request.GET.get('bpm_min')
    bpm_max = request.GET.get('bpm_max')
    cancion_id = request.GET.get('cancion_id')

    canciones = Cancion.objects.all()
    recomendaciones = []
    cancion_actual = None

    if bpm_min and bpm_max:
        canciones = canciones.filter(bpm__range=(bpm_min, bpm_max))
    elif bpm_min:
        canciones = canciones.filter(bpm__gte=bpm_min)
    elif bpm_max:
        canciones = canciones.filter(bpm__lte=bpm_max)

    if cancion_id:
        cancion_actual = get_object_or_404(Cancion, id=cancion_id)

        posibles = Cancion.objects.exclude(id=cancion_actual.id)

        for r in posibles:
            score = 0

            diff = abs(r.bpm - cancion_actual.bpm)

            if diff <= 5:
                score += 50
            elif diff <= 10:
                score += 30
            elif diff <= 15:
                score += 10

            if r.genero == cancion_actual.genero:
                score += 25

            if r.energia == cancion_actual.energia:
                score += 25

            if score > 0:
                recomendaciones.append({
                    'cancion': r,
                    'score': score
                })

        recomendaciones = sorted(
            recomendaciones,
            key=lambda x: x['score'],
            reverse=True
        )

    return render(request, 'inicio.html', {
        'canciones': canciones,
        'bpm_min': bpm_min,
        'bpm_max': bpm_max,
        'recomendaciones': recomendaciones,
        'cancion_actual': cancion_actual
    })
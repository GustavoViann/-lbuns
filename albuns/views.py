import json

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods

from .models import Album


@csrf_exempt
@require_http_methods(["GET", "POST"])
def api_album(request):
    if request.method == "GET":
        albuns = list(Album.objects.values())
        return JsonResponse(albuns, safe=False)

    try:
        dados = json.loads(request.body or "{}")
        titulo = str(dados.get("titulo", "")).strip()
        artista = str(dados.get("artista", "")).strip()
        ano = dados.get("ano")
        avaliacao = dados.get("avaliacao", dados.get("avaliação"))

        if not titulo or not artista or not ano or avaliacao is None:
            return JsonResponse({"erro": "Preencha título, artista, data e avaliação."}, status=400)
        if avaliacao < 0 or avaliacao > 10:
            return JsonResponse({"erro": "A avaliação deve estar entre 0 e 10."}, status=400)
        if ano < 1900 or ano > 2026:
            return JsonResponse({"erro": "O ano deve estar entre 1900 e 2026."}, status=400)
        
        novo_album = Album.objects.create(
            titulo=titulo,
            artista=artista,
            ano=ano,
            avaliacao=float(avaliacao),
        )

        return JsonResponse({
            "id": novo_album.id,
            "titulo": novo_album.titulo,
            "artista": novo_album.artista,
            "ano": novo_album.ano,
            "avaliacao": novo_album.avaliacao,
        }, status=201)
    except (json.JSONDecodeError, TypeError, ValueError):
        return JsonResponse({"erro": "Os dados enviados são inválidos."}, status=400)
    
@require_http_methods(["GET"])
def api_resumo(request):
    albuns = Album.objects.all()
    total = len(albuns)
    if total == 0:
        return JsonResponse({"total": 0, "media_avaliacao": 0.0, "melhor": None})
    soma = 0
    melhor = albuns[0]
    for album in albuns:
        soma += album.avaliacao
        if album.avaliacao > melhor.avaliacao:
            melhor = album
    media = round(soma / total, 2)
    return JsonResponse({
        "total": total,
        "media_avaliacao": media,
        "melhor": melhor.titulo,
    })

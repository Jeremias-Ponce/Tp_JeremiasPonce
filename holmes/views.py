from django.shortcuts import render

# Vista de la página principal
def inicio(request):
    return render(request, 'inicio.html')

# Vista con la biografía del detective
def sobre_sherlock(request):
    return render(request, 'sobre.html')

# Vista con la lista de casos resueltos
def casos(request):
    return render(request, 'casos.html')

# Vista explicando la técnica de memoria
def palacio(request):
    return render(request, 'palacio.html')

# Página de contacto para los clientes
def contacto(request):
    return render(request, 'contacto.html')
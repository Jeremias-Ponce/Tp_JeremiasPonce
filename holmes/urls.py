from django.urls import path
from . import views

# Definición de las rutas web de la aplicación
urlpatterns = [
    path('', views.inicio, name='inicio'), # Ruta raíz (Home)
    path('sobre/', views.sobre_sherlock, name='sobre'),
    path('casos/', views.casos, name='casos'),
    path('palacio/', views.palacio, name='palacio'),
    path('contacto/', views.contacto, name='contacto'), 
]
# paginas/urls.py
from django.urls import path
from .views import VistaInicio, VistaAcercaDe, VistaProyectos, vista_saludo, vista_cuadrado

urlpatterns = [
    path("saludo/<str:nombre>/", vista_saludo, name="saludo"),
    path("cuadrado/<int:numero>/", vista_cuadrado, name="cuadrado"),
    path("proyectos/", VistaProyectos.as_view(), name="proyectos"),
    path("acerca-de/", VistaAcercaDe.as_view(), name="acerca_de"),
    path("", VistaInicio.as_view(), name="inicio"),
]
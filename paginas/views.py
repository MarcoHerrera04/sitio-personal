# paginas/views.py
from django.shortcuts import render
from django.views.generic import TemplateView

# Create your views here.
# def vista_inicio(request):
#     contexto = {
#         "habilidades": ["Python", "Django", "Git"],
#         "mensaje": "GRACIAS por VISITAR mi sitio.",
#     }
#     return render(request, "inicio.html", contexto)

class VistaInicio(TemplateView):
    template_name = "inicio.html"

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto["habilidades"] = ["Python", "Django", "Git"]
        contexto["mensaje"] = "GRACIAS por VISITAR mi sitio."
        return contexto

# def vista_acerca_de(request):
#     contexto = {
#         "nombre": "Ana",
#         "edad": 20,
#     }
#     return render(request, "acerca_de.html", contexto)

class VistaAcercaDe(TemplateView):
    template_name = "acerca_de.html"

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto["nombre"] = "Marco"
        contexto["edad"] = 22
        return contexto

def vista_saludo(request, nombre):
    return render(request, "saludo.html", {"nombre": nombre})

# Reto 2.1
# def vista_proyectos(request):
#     contexto = {
#         "proyectos": ["Proyecto 1", "Proyecto 2", "Proyecto 3"],
#     }
#     return render(request, "proyectos.html", contexto)

# Reto 2.2
class VistaProyectos(TemplateView):
    template_name = "proyectos.html"

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto["proyectos"] = ["Proyecto 1", "Proyecto 2", "Proyecto 3"]
        return contexto

# Reto 2.3
def vista_cuadrado(request, numero):
    contexto = {
        "numero": numero,
        "cuadrado": numero * numero,
    }
    return render(request, "cuadrado.html", contexto)
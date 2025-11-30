from django.shortcuts import render

# Create your views here.



from django.http import HttpResponse

def department_list(request):
    """Barcha bo'limlar ro'yxatini ko'rish."""
    return HttpResponse("<h1>Departments App: Bo'limlar Katalogi</h1><p>Kompaniyaning barcha bo'limlari ro'yxati.</p>")

def department_detail(request, dept_slug):
    """Alohida bo'lim haqida batafsil ma'lumot funksiyasi."""
    return HttpResponse(f"<h1>Departments App: Bo'lim: {dept_slug}</h1><p>Bo'lim boshlig'i va xodimlar soni.</p>")
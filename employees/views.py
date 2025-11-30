from django.shortcuts import render

# Create your views here.



from django.http import HttpResponse

def employee_list(request):
    """Barcha xodimlar ro'yxatini ko'rsatish."""
    return HttpResponse("<h1>Employees App: Xodimlar Ro'yxati</h1><p>Barcha faol xodimlar shu yerda.</p>")

def employee_detail(request, employee_id):
    """Alohida xodim haqida batafsil ma'lumot funksiyasi."""
    return HttpResponse(f"<h1>Employees App: Xodim ID: {employee_id}</h1><p>Tanlangan xodimning lavozimi va aloqa ma'lumotlari.</p>")
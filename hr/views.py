from django.shortcuts import render

# Create your views here.



from django.http import HttpResponse

def recruit_employee(request):
    """Yangi xodimni ishga olish jarayoni (forma)."""
    return HttpResponse("<h1>HR App: Ishga Qabul Qilish</h1><p>Yangi xodim ma'lumotlarini kiriting.</p>")

def payroll_report(request, month_name):
    """Berilgan oy uchun maosh hisobotini ko'rish."""
    return HttpResponse(f"<h1>HR App: Maosh Hisoboti - {month_name}</h1><p>Oylik maoshlar hisoboti.</p>")
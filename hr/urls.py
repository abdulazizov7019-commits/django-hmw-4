
from django.urls import path
from . import views

urlpatterns = [

    path('recruit/', views.recruit_employee, name='recruit_employee'),

    path('payroll/<str:month_name>/', views.payroll_report, name='payroll_report'),
]
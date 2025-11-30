
from django.urls import path
from . import views

urlpatterns = [

    path('list/', views.department_list, name='department_list'),

    
    path('<str:dept_slug>/', views.department_detail, name='department_detail'),
]
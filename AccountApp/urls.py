
from . import views
from django.urls import path


urlpatterns = [
    path('home/<str:class_name>/', views.home, name='home'),
    path('doctors/', views.doctorList, name='doctor_list'),
    path('doctorsLV/', views.doctorListView.as_view(), name='doctorLV'),
    path('doctors/<int:doctor_id>/', views.doctorDetail, name='doctor_detail'),
]
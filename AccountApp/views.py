from django.http import HttpResponse
from django.shortcuts import render
from AccountApp.models import Doctor
from django.views.generic import ListView
from django.http import Http404



# Create your views here.

def home(request, class_name):
    return HttpResponse(f"Welcome to the Medical Cabinet Management System! You are in the {class_name} class.".encode("utf-8"))

def doctorList(request):
    # Logic to retrieve and display the list of doctors
    doctors = Doctor.objects.all()
    return render(request, 'Account/doctorlist.html', {'doctors': doctors})



class doctorListView(ListView):
    model = Doctor
    template_name = 'Account/doctorlist.html'
    context_object_name = 'doctors'

def doctorDetail(request, doctor_id):
    # Logic to retrieve and display the details of a specific doctor
    try:
        doctor = Doctor.objects.get(id=doctor_id)
    except Doctor.DoesNotExist:
        # Handle the case where the doctor with the given ID does not exist
        raise Http404("Doctor does not exist")
    context = {'doctor': doctor,'rdv':doctor.appointments.select_related('patient').all()}
    return render(request, 'Account/doctor_detail.html', context)


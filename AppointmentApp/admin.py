from django.contrib import admin
from AppointmentApp.models import Appointment

# Register your models here.

@admin.action(description="update selected appointments ")
def update_appointments(modeladmin, request, queryset):
    queryset.update(status="CONFIRMED")


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('doctor', 'patient', 'appointment_date', 'status')
    list_filter = ('status', 'doctor', 'patient')
    search_fields = ('doctor__first_name', 'doctor__last_name', 'patient__first_name', 'patient__last_name')
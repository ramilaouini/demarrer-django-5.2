from django.shortcuts import render, redirect
from django.contrib import messages
from django.utils import timezone
from .models import Appointment
from .forms import AppointmentForm
from AccountApp.models import Doctor, Patient

def home(request):
    total_doctors = Doctor.objects.count()
    total_patients = Patient.objects.count()
    total_appointments = Appointment.objects.count()
    upcoming_appointments = (
        Appointment.objects.filter(appointment_date__gte=timezone.now())
        .select_related("doctor", "patient")
        .order_by("appointment_date")[:5]
    )
    doctors = Doctor.objects.prefetch_related("specialties")[:4]
    return render(request, "home.html", {
        "total_doctors": total_doctors,
        "total_patients": total_patients,
        "total_appointments": total_appointments,
        "upcoming_appointments": upcoming_appointments,
        "doctors": doctors,
    })

def appointment_list(request):
    appointments = (
        Appointment.objects.select_related("doctor", "patient")
        .order_by("-appointment_date")
    )
    return render(request, "appointments.html", {
        "appointments": appointments,
    })

def appointment_create(request):
    if request.method == "POST":
        form = AppointmentForm(request.POST, request.FILES)
        if form.is_valid():
            appointment = form.save()
            messages.success(request, f"Rendez-vous réservé avec succès pour {appointment.patient} !")
            return redirect("appointment_list")
    else:
        form = AppointmentForm()
    return render(request, "appointment_form.html", {"form": form})

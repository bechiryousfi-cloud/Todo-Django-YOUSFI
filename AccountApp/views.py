from django.http import HttpResponse, Http404
from django.shortcuts import render
from django.views.generic import ListView, CreateView
from django.urls import reverse_lazy
from .models import Speciality

def Home(request, name):
    return HttpResponse(f'Hello, {name}!')

def ListSpecialties(request):
    specialties = Speciality.objects.all()
    return render(request, 'accounts/list_specialty.html',
                  {'specialties': specialties})

def DetailsSpecialty(request, id):
    try:
        specialty = Speciality.objects.get(pk=id)
    except Speciality.DoesNotExist:
        raise Http404('Spécialité inexistante')
    return render(request, 'accounts/details_specialty.html',
                  {'specialty': specialty})

class ListSpecialtyView(ListView):
    model = Speciality
    template_name = 'accounts/list_specialty.html'
    context_object_name = 'specialties'

class AddSpecialtyView(CreateView):
    model = Speciality
    template_name = 'accounts/form.html'
    fields = ['name']
    success_url = reverse_lazy('listSpecialties')
from django.contrib import admin
from .models import User, Doctor, Patient, Speciality
from django.contrib.auth.admin import UserAdmin

admin.site.register(User, UserAdmin)
admin.site.register(Speciality)

@admin.register(Doctor)
class DoctorAdminPerso(admin.ModelAdmin):
    list_display = (
        'id', 
        'username', 
        'first_name',
        'last_name', 
        'email', 
        'license_number', 
        'phone_number',
    )

    list_filter = ('specialities',)

    list_editable = ('phone_number',)

    search_fields = ('first_name', 'last_name')

    list_per_page = 2
    ordering = ('username',)

    def save_model(self, request, obj, form, change):   
        if not change:
            obj.set_password(obj.password)
        super().save_model(request, obj, form, change)

@admin.register(Patient)
class PatientAdminPerso(admin.ModelAdmin):
    list_display = (
        'id',
        'username',
        'first_name',
        'last_name',
        'email',
        'national_id',
        'phone_number',
        'birth_date',
    )

    list_filter = ('birth_date',)

    list_editable = ('phone_number',)

    search_fields = ('first_name', 'last_name')

    list_per_page = 2
    ordering = ('username',)
    def save_model(self, request, obj, form, change):  
        if not change:
            obj.set_password(obj.password)
        super().save_model(request, obj, form, change)

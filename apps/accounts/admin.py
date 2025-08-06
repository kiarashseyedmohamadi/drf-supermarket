from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .forms import CustomUserChangeForm,CustomUserCreationForm
from . models import CustomUser

class CustomUserAdmin(UserAdmin):
    form = CustomUserChangeForm
    add_form = CustomUserCreationForm
    
    list_display = ('mobile_number', 'email', 'name', 'family','gender', 'is_staff', 'is_active')
    list_filter = ('is_staff', 'is_active', 'gender')
    search_fields = ('mobile_number', 'email', 'name', 'family')
    ordering = ('mobile_number',)
    filter_horizontal = ('groups','user_permissions')

 
    fieldsets = (
        (None, {'fields': ('mobile_number', 'email', 'password')}),
        ('اطلاعات شخصی', {'fields': ('name', 'family', 'gender')}),
        ('دسترسی‌ها', {'fields': ('is_active', 'is_staff', 'is_superuser','groups','user_permissions')}),
    )
        
    
    add_fieldsets = (
        (None, {'fields': ('mobile_number', 'email', 'name', 'family', 'gender', 'password1', 'password2', 'is_active', 'is_staff')}),
    )

admin.site.register(CustomUser,CustomUserAdmin)
    
    
    
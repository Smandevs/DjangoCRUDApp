from django.contrib import admin
from .models import Staff
from .models import Students
# Register your models here.
class studentAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "phone", "gender", "country")

class StaffAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "phone", "home_address", "staffId", "designation")

admin.site.register(Students, studentAdmin)
admin.site.register(Staff, StaffAdmin)

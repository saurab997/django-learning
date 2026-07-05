from django.contrib import admin
from .models import Student,School

class StudentAdmin(admin.ModelAdmin):
    search_fields = ['name']
    list_filter = ['is_present']
    list_display = ['id', 'name', 'phone', 'course','age','institution'] #column name display in the table 
    
admin.site.register(School)
admin.site.register(Student,StudentAdmin)

# Register your models here.

admin.site.site_header = "Guesser Admin"
admin.site.site_title = "Guesser Admin Portal"
admin.site.index_title = "Welcome to Guesser Portal"

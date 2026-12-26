from django.contrib import admin
from .models import StudentProfile, InternshipRequest


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ('student_id', 'user', 'gpa', 'major')
    search_fields = ('student_id', 'user__username', 'major')


@admin.register(InternshipRequest)
class InternshipRequestAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'student',
        'company_name',
        'position',
        'start_date',
        'end_date',
        'status',
        'created_at',
    )

    list_filter = ('status', 'created_at')

    search_fields = (
        'student__student_id',
        'student__user__username',
        'company_name',
        'position',
    )

    readonly_fields = ('created_at',)

    ordering = ('-created_at',)
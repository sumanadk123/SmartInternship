from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser
from internships.models import InternshipRequest

admin.site.register(CustomUser, UserAdmin)

@admin.register(InternshipRequest)
class InternshipRequestAdmin(admin.ModelAdmin):

    list_display = (
        'student',
        'company_name',
        'position',
        'status',
        'created_at',
        'reviewed_by',
    )

    list_filter = (
        'status',
        'created_at',
    )

    search_fields = (
        'student__username',
        'company_name',
        'position',
    )

    readonly_fields = (
        'student',
        'reviewed_by',
        'reviewed_at',
        'created_at',
    )

    ordering = ('-created_at',)
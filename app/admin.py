from django.contrib import admin
from .models import (
    Branch,
    Student,
    Company,
    PlacementDrive,
    StudentPlacement,
)

# Register your models here.
admin.site.register([
    Branch,
    Company,
    StudentPlacement,
])


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    def full_name(self,obj):
        return f"{obj.first_name} {obj.last_name}"
    
#     fields = (
#     "roll_no",
#     "first_name",
#     "last_name",
# )

    list_display = [
        "full_name",
        "roll_no",       
        "branch",
        "cgpa"
        ]
    
    search_fields = ( "first_name", "last_name", "roll_no")

    list_filter = ("branch",)
    ordering = ("branch__branch_name","-cgpa","roll_no")
    readonly_fields = ("roll_no",)
    def get_readonly_fields(self, request, obj = None):
        if obj is None:
            return []
        return ["roll_no"]
    
    fieldsets = [
        ("Student Information",{
            'fields' : ("roll_no","first_name","last_name")
        }),
        ("Academic Information",{
            'fields' : ("branch","cgpa")
        }),
        ("profile",{
            'fields' : ("profile_picture",)
        })
    ]


@admin.register(PlacementDrive)
class PlacementDriveAdmin(admin.ModelAdmin):

    @admin.display(description="Eligible Branches")
    def branch_list(self, obj):
        return " | ".join(
            obj.eligible_branches.values_list("branch_name", flat=True)
        )

    list_display = (
        "company",
        "branch_list",
        "eligible_cgpa",
        "role",
        "drive_date",
        "status"
    )

    list_editable = ['status']
    actions = ["mark_as_completed"]
    @admin.action(description='Mark selected placement drives as completed')
    def mark_as_completed(modeladmin, request, queryset):
        queryset.update(status = 'Completed')
        selected_count = queryset.count() 
        modeladmin.message_user(request,f"{selected_count} placement drive(s) marked as completed successfully")

    


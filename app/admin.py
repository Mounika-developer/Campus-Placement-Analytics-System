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
    Company
])

class StudentPlacementInline(admin.TabularInline):
    model = StudentPlacement
    extra = 0


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    @admin.display(description="Full Name")
    def full_name(self,obj):
        return f"{obj.first_name} {obj.last_name}"

    list_per_page = 50
    list_display = [
        "full_name",
        "roll_no",       
        "branch",
        "cgpa"
        ]
    list_display_links = (
        "full_name",
        "roll_no",
    )
    search_fields = ( "first_name", "last_name", "roll_no")

    list_filter = ("branch",)
    ordering = ("branch__branch_name","-cgpa","roll_no")
    readonly_fields = ("roll_no",)
    list_select_related = ("branch",)
    def get_readonly_fields(self, request, obj = None):
        if obj is None:
            return []
        return ["roll_no"]
    
    fieldsets = (
        ("Student Information",{
            'fields' : ("roll_no","first_name","last_name")
        }),
        ("Academic Information",{
            'fields' : ("branch","cgpa")
        }),
        ("profile",{
            'fields' : ("profile_picture",)
        })
    )

    inlines = [StudentPlacementInline]

    # def save_model(self, request, obj, form, change):
    #     if not change:
    #          # New object
    #     else:
    #         # Existing object


@admin.register(PlacementDrive)
class PlacementDriveAdmin(admin.ModelAdmin):
    
    search_fields = (
        "company__company_name",
        "role",
        )

    
    @admin.display(description="Eligible Branches")
    def branch_list(self, obj):
        return " | ".join(
            obj.eligible_branches.values_list("branch_name", flat=True)
        )

    def get_queryset(self, request):
        queryset = super().get_queryset(request)
        return queryset.prefetch_related("eligible_branches")

    filter_horizontal = ("eligible_branches",)

    date_hierarchy = "drive_date"
    list_per_page = 50

    list_display = (
        "company",
        "branch_list",
        "eligible_cgpa",
        "role",
        "drive_date",
        "status"
    )
    list_display_links = ("company",)

    list_select_related = ("company",)
    list_editable = ['status']
    actions = ["mark_as_completed"]
    @admin.action(description='Mark selected placement drives as completed')
    def mark_as_completed(modeladmin, request, queryset):
        queryset.update(status = 'Completed')
        selected_count = queryset.count() 
        modeladmin.message_user(request,f"{selected_count} placement drive(s) marked as completed successfully")

@admin.register(StudentPlacement)
class StudentPlacementAdmin(admin.ModelAdmin):
     list_per_page = 50
     list_display = (
         "student",
         "placement_drive",
         "application_status",
         "offer_status",
         "selection_date",
         "application_date"
     )

     search_fields = ("student__first_name", "student__last_name","student__roll_no", "placement_drive__company__company_name")
     autocomplete_fields = (
            "student",
              "placement_drive"
              )
     list_select_related = (
         "student",
         "placement_drive",
         )

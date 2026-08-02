from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

# Create your models here.
class Branch(models.Model):
    branch_name = models.CharField(max_length= 100, unique=True)
    branch_code = models.CharField(max_length=5, unique=True)
    department = models.CharField(max_length=60)
    def __str__(self):
        return self.branch_name

skill_validators = [
        MinValueValidator(0),
        MaxValueValidator(100)
        ]
  
class Student(models.Model):

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    roll_no = models.CharField(max_length=20, primary_key=True)
    branch = models.ForeignKey(Branch, on_delete = models.PROTECT)
    cgpa = models.DecimalField(max_digits = 4, decimal_places=2)
    email = models.EmailField(max_length= 100, unique= True)
    phone_number = models.CharField(max_length=10)
    graduation_year = models.PositiveIntegerField()
    technical_skill = models.PositiveSmallIntegerField(validators=skill_validators)
    coding_skill = models.PositiveSmallIntegerField(validators=skill_validators)
    aptitude_skill = models.PositiveSmallIntegerField(validators=skill_validators )
    communication_skill = models.PositiveSmallIntegerField(validators=skill_validators)
    problem_solving_skill = models.PositiveSmallIntegerField(validators=skill_validators)
    profile_picture = models.ImageField(
        upload_to='profile_pictures/',
        null=True, blank=True
    )

    # def full_name(self,Student):
    #     return f"{Student.first_name} {Student.last_name}",

    def __str__(self):
        return f"{self.roll_no} - {self.first_name} {self.last_name}"

class Company(models.Model):
    company_name = models.CharField(max_length=50, unique=True)
    industry = models.CharField(max_length=50)
    company_logo = models.ImageField(
        upload_to='company_logo/',null=True, blank=True
    )

    def __str__(self):
        return self.company_name
    
STATUS_CHOICES = [
    ("Upcoming", "Upcoming"),
    ("Ongoing", "Ongoing"),
    ("Completed", "Completed"),
    ("Cancelled", "Cancelled"),
]

class PlacementDrive(models.Model):
    company = models.ForeignKey(Company, on_delete= models.PROTECT)
    drive_date = models.DateField()
    role = models.CharField(max_length=100)
    package_lpa = models.DecimalField(max_digits=4, decimal_places=1)
    eligible_cgpa = models.DecimalField(max_digits = 4, decimal_places=2)
    eligible_branches =models.ManyToManyField(Branch)
    status = models.CharField(
        max_length=15,
        choices=STATUS_CHOICES
        )
    hiring_capacity = models.PositiveIntegerField()
    academic_year = models.CharField(max_length=10)
    def __str__(self):
        return f"{self.company.company_name} - {self.role} - {self.drive_date}"
    
    
    
OFFER_CHOICES = [
    ("Accepted","Accepted"),
    ("Declined","Declined")
]

APPLICATION_CHOICES = [
    ("Applied", "Applied"),
    ("Eligible", "Eligible"),
    ("Shortlisted", "Shortlisted"),
    ("Selected", "Selected"),
    ("Rejected", "Rejected"),
]

class StudentPlacement(models.Model):
    student = models.ForeignKey(Student, on_delete=models.PROTECT)
    placement_drive = models.ForeignKey(PlacementDrive, on_delete=models.PROTECT)
    application_status = models.CharField(max_length=30,choices=APPLICATION_CHOICES )
    offer_status = models.CharField(max_length=20,choices=OFFER_CHOICES, null=True, blank=True)
    selection_date = models.DateField(null=True, blank=True)
    application_date = models.DateField()
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["student", "placement_drive"],
                name="unique_student_placement"
            )
        ]


    




    
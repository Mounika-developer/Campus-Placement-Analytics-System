from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request,"index.html")

def students(request):
    return render(request, "students.html")

def companies(request):
    return render(request, "companies.html")

def reports(request):
    return render(request, "reports.html")

def recommendations(request):
    return render(request, "recommendations.html")

def settings(request):
    return render(request, "settings.html")

def about(request):
    return render(request, "about.html")

def analytics(request):
    return render(request, "analytics.html")


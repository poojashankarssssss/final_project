from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.db.models import Q

from .models import Scheme, Semester, Subject, StudyMaterial, Project
from .forms import StudyMaterialForm, ProjectForm

from django.shortcuts import render

def dashboard(request):
    return render(request, 'dashboard.html')

# ============================
# DASHBOARD
# ============================
def dashboard(request):
    total_materials = StudyMaterial.objects.count()
    total_notes = StudyMaterial.objects.filter(material_type="notes").count()
    total_question_papers = StudyMaterial.objects.filter(material_type="question_paper").count()

    return render(request, "dashboard.html", {
        "total_materials": total_materials,
        "total_notes": total_notes,
        "total_question_papers": total_question_papers,
    })


# ============================
# SCHEME LIST
# ============================
def scheme_list(request):
    schemes = Scheme.objects.all()
    return render(request, "scheme_list.html", {"schemes": schemes})


# ============================
# SEMESTER LIST
# ============================
def semester_list(request, scheme_id):
    scheme = get_object_or_404(Scheme, id=scheme_id)
    semesters = Semester.objects.filter(scheme=scheme)
    return render(request, "semester_list.html", {
        "scheme": scheme,
        "semesters": semesters
    })


# ============================
# SUBJECT LIST
# ============================
def subject_list(request, semester_id):
    semester = get_object_or_404(Semester, id=semester_id)
    subjects = Subject.objects.filter(semester=semester)
    return render(request, "subject_list.html", {
        "semester": semester,
        "subjects": subjects
    })


# ============================
# STUDY MATERIAL LIST (SEARCH)
# ============================
def material_list(request, subject_id):
    subject = get_object_or_404(Subject, id=subject_id)

    query = request.GET.get('q', '').strip()
    materials = StudyMaterial.objects.filter(subject=subject)

    if query:
        materials = materials.filter(
            Q(title__icontains=query) |
            Q(material_type__icontains=query)
        )

    return render(request, "materials.html", {
        "subject": subject,
        "materials": materials,
        "query": query,
    })


# ============================
# UPLOAD STUDY MATERIAL
# ============================
@login_required
def upload_material(request, subject_id):
    subject = get_object_or_404(Subject, id=subject_id)

    if request.method == "POST":
        form = StudyMaterialForm(request.POST, request.FILES)
        if form.is_valid():
            material = form.save(commit=False)
            material.subject = subject
            material.save()
            return redirect("material_list", subject_id=subject_id)
    else:
        form = StudyMaterialForm()

    return render(request, "upload_material.html", {
        "form": form,
        "subject": subject
    })


# ============================
# LOGIN
# ============================
def faculty_login(request):
    if request.method == "POST":
        uname = request.POST.get("username")
        pwd = request.POST.get("password")
        user = authenticate(username=uname, password=pwd)

        if user:
            login(request, user)
            return redirect("dashboard")

        return render(request, "faculty_login.html", {"error": "Invalid Credentials"})

    return render(request, "faculty_login.html")


# ============================
# DOWNLOADS PAGE
# ============================
def downloads(request):
    query = request.GET.get("q", "").strip()
    materials = StudyMaterial.objects.all().order_by("-uploaded_at")

    if query:
        materials = materials.filter(
            Q(title__icontains=query) |
            Q(material_type__icontains=query)
        )

    return render(request, "downloads.html", {
        "materials": materials,
        "query": query,
    })


# ============================
# DELETE STUDY MATERIAL
# ============================
@login_required
def delete_material(request, pk):
    material = get_object_or_404(StudyMaterial, pk=pk)
    subject_id = material.subject.id
    material.file.delete()
    material.delete()
    return redirect("material_list", subject_id=subject_id)


# ============================
# FACULTIES PAGE
# ============================
def faculty_list(request):
    return render(request, "faculties.html")


# ===========================================
# PROJECTS
# ===========================================

# -------- PROJECT LIST --------
def project_titles(request):
    query = request.GET.get("q", "").strip()
    projects = Project.objects.all().order_by("-uploaded_at")

    if query:
        projects = projects.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query)
        )

    return render(request, "projects.html", {
        "projects": projects,
        "count": projects.count(),
        "query": query,
    })


# -------- UPLOAD PROJECT --------
@login_required
def upload_project(request):
    if request.method == "POST":
        form = ProjectForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("project_titles")
    else:
        form = ProjectForm()

    return render(request, "upload_project.html", {"form": form})


# -------- DELETE PROJECT --------
@login_required
def delete_project(request, pk):
    project = get_object_or_404(Project, pk=pk)
    project.file.delete()
    project.delete()
    return redirect("project_titles")

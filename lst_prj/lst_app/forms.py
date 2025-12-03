from django import forms
from .models import StudyMaterial, Project


# ---------------- STUDY MATERIAL FORM ----------------
class StudyMaterialForm(forms.ModelForm):
    class Meta:
        model = StudyMaterial
        fields = ["title", "file", "material_type"]

        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control"}),
            "material_type": forms.Select(attrs={"class": "form-select"}),
            "file": forms.FileInput(attrs={"class": "form-control"}),
        }


# ---------------- PROJECT FORM ----------------
class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ["subject", "title", "description", "file"]

        widgets = {
            "subject": forms.Select(attrs={"class": "form-select"}),
            "title": forms.TextInput(attrs={"class": "form-control"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
            "file": forms.FileInput(attrs={"class": "form-control"}),
        }

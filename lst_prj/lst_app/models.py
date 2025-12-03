from django.db import models


# ============================
# SCHEME MODEL
# ============================
class Scheme(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name


# ============================
# SEMESTER MODEL
# ============================
class Semester(models.Model):
    scheme = models.ForeignKey(
        Scheme,
        on_delete=models.CASCADE,
        related_name="semesters"
    )
    number = models.PositiveSmallIntegerField()

    class Meta:
        unique_together = ('scheme', 'number')

    def __str__(self):
        return f"{self.scheme.name} — Sem {self.number}"


# ============================
# SUBJECT MODEL
# ============================
class Subject(models.Model):
    semester = models.ForeignKey(
        Semester,
        on_delete=models.CASCADE,
        related_name="subjects"
    )
    name = models.CharField(max_length=100)

    class Meta:
        unique_together = ('semester', 'name')

    def __str__(self):
        return f"{self.name} ({self.semester})"


# ============================
# STUDY MATERIAL MODEL
# ============================
class StudyMaterial(models.Model):
    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name="materials"
    )
    title = models.CharField(max_length=200)
    file = models.FileField(upload_to="materials/")

    # Search & Filtering useful field
    material_type = models.CharField(
        max_length=50,
        choices=[
            ('notes', 'Notes'),
            ('question_paper', 'Question Paper'),
            ('lab_manual', 'Lab Manual'),
        ],
        default='notes'
    )

    description = models.TextField(blank=True, null=True)   # 👈 Added (useful for search)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.subject.name} ({self.material_type})"


# ============================
# PROJECT MODEL
# ============================
class Project(models.Model):
    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name="projects",
        null=True,
        blank=True
    )
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    file = models.FileField(upload_to="projects/")
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

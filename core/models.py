from django.db import models

# Create your models here.

class JobDescription(models.Model):
    title = models.CharField(max_length=200)
    company = models.CharField(max_length=200, blank=True)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
class Resume(models.Model):
    candidate_name = models.CharField(max_length=200)
    email = models.EmailField(blank=True)
    uploaded_file = models.FileField(upload_to='resumes/')
    raw_text = models.TextField(blank=True)
    extracted_skills = models.TextField(blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.candidate_name
    
class MatchScore(models.Model):
    resume = models.ForeignKey(
        Resume,
        on_delete=models.CASCADE,
        related_name='scores'
    )
    job = models.ForeignKey(
        JobDescription,
        on_delete=models.CASCADE,
        related_name='scores'
    )
    score = models.FloatField(default=0.0)
    matched_skills = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-score']

    def __str__(self):
        return f"{self.resume} → {self.job} ({self.score:.1f})"
    


from django.contrib import admin
from .models import Resume, JobDescription, MatchScore

@admin.register(JobDescription)
class JobDescriptionAdmin(admin.ModelAdmin):
    list_display = ('title', 'company', 'created_at')
    search_fields = ('title', 'company', 'description')
    list_filter = ('created_at',)
    ordering = ('-created_at',)

@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    list_display = ('candidate_name', 'email', 'skill_count', 'uploaded_at')
    search_fields = ('candidate_name', 'email')
    readonly_fields = ('raw_text', 'extracted_skills', 'uploaded_at')
    list_filter = ('uploaded_at',)

    def skill_count(self, obj):
        if not obj.extracted_skills:
            return 0
        return len(obj.extracted_skills.split(','))
    skill_count.short_description = 'Skills found'

@admin.register(MatchScore)
class MatchScoreAdmin(admin.ModelAdmin):
    list_display = ('candidate', 'job', 'score_display', 'matched_skills_count', 'created_at')
    list_filter = ('job',)
    search_fields = ('resume__candidate_name', 'job__title')
    ordering = ('-score',)
    readonly_fields = ('resume', 'job', 'score', 'matched_skills', 'created_at')

    def candidate(self, obj):
        return obj.resume.candidate_name
    candidate.short_description = 'Candidate'

    def score_display(self, obj):
        from django.utils.html import format_html
        color = '#1D9E75' if obj.score >= 60 else '#BA7517' if obj.score >= 35 else '#E24B4A'
        return format_html(
            '<strong style="color:{}">{:.1f}</strong>',
            color, obj.score
        )
    score_display.short_description = 'ATS Score'
    score_display.allow_tags = True

    def matched_skills_count(self, obj):
        if not obj.matched_skills:
            return 0
        return len(obj.matched_skills.split(','))
    matched_skills_count.short_description = 'Matched skills'
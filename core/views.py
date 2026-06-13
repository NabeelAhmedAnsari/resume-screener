# core/views.py
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Resume, JobDescription, MatchScore
from .utils.parser import extract_text
from .utils.nlp import extract_skills
from .utils.matcher import compute_ats_score

def home(request):
    return render(request, 'core/home.html')

def upload_resume(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        file = request.FILES.get('resume_file')

        # basic validation
        if not name or not file:
            messages.error(request, 'Name and resume file are required.')
            return render(request, 'core/upload.html')

        # save the resume object — file gets written to disk here
        resume = Resume.objects.create(
            candidate_name=name,
            email=email,
            uploaded_file=file,
        )

        # NOW extract text — file is on disk, resume.uploaded_file.path works
        text = extract_text(resume.uploaded_file.path)
        skills = extract_skills(text)

        resume.raw_text = text
        resume.extracted_skills = ", ".join(skills)
        resume.save()

        # score against every job in the database
        for job in JobDescription.objects.all():
            score = compute_ats_score(text, job.description)
            MatchScore.objects.create(
                resume=resume,
                job=job,
                score=score,
                matched_skills=", ".join(skills),
            )

        return redirect('results', pk=resume.pk)

    # GET request — just show the upload form
    return render(request, 'core/upload.html')


def results(request, pk):
    resume = Resume.objects.get(pk=pk)
    matches = MatchScore.objects.filter(resume=resume).order_by('-score')
    return render(request, 'core/results.html', {
        'resume': resume,
        'matches': matches,
    })
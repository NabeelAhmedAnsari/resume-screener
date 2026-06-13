from django.urls import path
from .views import home, upload_resume, results

urlpatterns = [
    path('', home, name='home'),
    path('upload/', upload_resume, name='upload'),
    path('results/<int:pk>/', results, name='results'),
]
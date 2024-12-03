"""
URL configuration for pro_curri project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.urls import path
from .views import ProgramListView, CurriculumListView, CourseListView

urlpatterns = [
    # Programs
    path('programs/', ProgramListView.as_view(), name='program-list'),

    # Curricula
    path('programs/<int:program_id>/curricula/', CurriculumListView.as_view(), name='curriculum-list'),

    # Courses
    path('courses/', CourseListView.as_view(), name='course-list'),
    path('curricula/<int:curriculum_id>/courses/', CourseListView.as_view(), name='curriculum-course-list'),
]

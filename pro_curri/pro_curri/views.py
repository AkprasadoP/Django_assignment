from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Program, Curriculum, Course
from .serializers import ProgramSerializer, CurriculumSerializer, CourseSerializer

class ProgramListView(APIView):
    """
    View for students to browse available programs.
    """
    def get(self, request):
        programs = Program.objects.all()
        serializer = ProgramSerializer(programs, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class CurriculumListView(APIView):
    """
    View for students to browse curricula for a specific program.
    """
    def get(self, request, program_id):
        curricula = Curriculum.objects.filter(program_id=program_id)
        if not curricula.exists():
            return Response({"detail": "No curricula found for this program."}, status=status.HTTP_404_NOT_FOUND)
        serializer = CurriculumSerializer(curricula, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class CourseListView(APIView):
    """
    View for students to browse all courses or courses in a specific curriculum.
    """
    def get(self, request, curriculum_id=None):
        if curriculum_id:
            courses = Course.objects.filter(curriculumcourse__curriculum_id=curriculum_id)
        else:
            courses = Course.objects.all()
        
        if not courses.exists():
            return Response({"detail": "No courses found."}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = CourseSerializer(courses, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

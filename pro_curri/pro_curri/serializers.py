from rest_framework import serializers
from .models import User, Program, Curriculum, Course, CurriculumCourse, CourseProposal, Notification

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'mobile_number', 'role']


class ProgramSerializer(serializers.ModelSerializer):
    class Meta:
        model = Program
        fields = ['id', 'name', 'description', 'created_at']


class CurriculumSerializer(serializers.ModelSerializer):
    program = ProgramSerializer()  # Nested serializer to include program details

    class Meta:
        model = Curriculum
        fields = ['id', 'program', 'name', 'description', 'created_at']


class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ['id', 'name', 'description', 'credits', 'prerequisites', 'created_at']


class CurriculumCourseSerializer(serializers.ModelSerializer):
    curriculum = CurriculumSerializer()  # Nested serializer to include curriculum details
    course = CourseSerializer()          # Nested serializer to include course details

    class Meta:
        model = CurriculumCourse
        fields = ['id', 'curriculum', 'course']


class CourseProposalSerializer(serializers.ModelSerializer):
    faculty = UserSerializer()  # Nested serializer to include faculty details
    course = CourseSerializer()  # Nested serializer to include course details (if exists)

    class Meta:
        model = CourseProposal
        fields = ['id', 'course', 'faculty', 'status', 'remarks', 'submitted_at', 'updated_at']


class NotificationSerializer(serializers.ModelSerializer):
    user = UserSerializer()  # Nested serializer to include user details

    class Meta:
        model = Notification
        fields = ['id', 'user', 'message', 'is_read', 'created_at']

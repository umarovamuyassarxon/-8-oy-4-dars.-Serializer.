from django.forms import model_to_dict
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import *


class CourseAPIView(APIView):
    def get(self, request: Request, pk: int = None):
        if not pk:
            courses = Course.objects.all()
            courses_list = []
            for course in courses:
                courses_list.append(
                    {
                        'id': course.id,
                        'name': course.name,
                        'description': course.description
                    }
                )
            return Response(courses_list)
        else:
            course = Course.objects.get(pk=pk)
            return Response(model_to_dict(course))


class StudentAPIView(APIView):
    def get(self, request: Request, pk: int = None):
        if not pk:
            students = Student.objects.all()
            student_list = []
            for student in students:
                student_list.append(
                    {
                        'id': student.id,
                        'full_name': student.full_name,
                        'address': student.address,
                        'birth_date': student.birth_date,
                        'duration': student.duration,
                        'phone_number': student.phone_number
                    }
                )
            return Response(student_list)
        else:
            student = Student.objects.get(pk=pk)
            return Response(model_to_dict(student))


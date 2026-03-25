from django.http import HttpResponse
from rest_framework import viewsets, permissions, status, generics, parsers
from rest_framework.views import APIView

from .models import Category, Course, User
from . import serializers, paginators
from rest_framework.decorators import action
from rest_framework.response import Response



def index(request):
    return HttpResponse('Hello World!')

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = serializers.CategorySerializer


class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = serializers.CourseSerializer
    pagination_class = paginators.MyPaginator
    permission_classes = [permissions.IsAuthenticated]

    def get_permissions(self):
        if self.request.method in ['POST', 'PUT', 'PATCH']:
            return [permissions.IsAuthenticated()]

        return [permissions.AllowAny()]


    def get_queryset(self):
        query = self.queryset

        q = self.request.query_params.get('q')

        if q:
            query = query.filter(subject__icontains=q)

        return query

    @action(methods=['get'], detail=True, url_path='lessons')
    def get_lessons(self, request, pk):
        course = self.get_object() # course = Course.objects.get(pk=pk)
        lessons = course.lesson_set.filter(active=True)
        
        return Response(serializers.LessonSerializer(lessons, many=True).data, status=status.HTTP_200_OK)



class UserView(viewsets.ViewSet, generics.CreateAPIView):
    queryset = User.objects.filter(is_active=True)
    serializer_class = serializers.UserSerializer
    parser_classes = [parsers.MultiPartParser]









from rest_framework.exceptions import ValidationError

from .models import Category, Course, Lesson, User
from rest_framework import serializers




class CategorySerializer(serializers.ModelSerializer):
    def validate_name(self, value):
        if not value.startswith('Cate'):
            raise ValidationError('invalid name')
    class Meta:
        model = Category
        fields = ['id', 'name']


class CourseSerializer(serializers.ModelSerializer):

    #CÁCH 2:

    def to_representation(self, instance):
        data = super().to_representation(instance)
        request = self.context.get('request')
        if request and instance.image:
            data['image'] = request.build_absolute_uri(f'/static/{instance.image.name}')
        return data

    #CÁCH 1:
    # image = serializers.SerializerMethodField()
    # def get_image(self, course):
    #     request = self.context.get('request')
    #     if course.image and request:
    #         return request.build_absolute_uri(f'/static/{course.image.name}')
    #     return None






    class Meta:
        model = Course
        fields = ['id', 'subject','description','created_date','image','category']


class LessonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields =  ['id', 'subject']

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'username','password', 'avatar']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = User(**validated_data)
        user.set_password(user.password)
        user.save()
        return user

        # first_name=validated_data['first_name']
        # last_name=validated_data['last_name']

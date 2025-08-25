from .models import *
from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username', 'email', 'password', 'first_name', 'last_name', 'age',
               'phone_number',]
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        try:
            user = UserProfile.objects.create_user(**validated_data)
            return user
        except Exception as e:
            return f'Ошибка сервере брат {e}'

    def to_representation(self, instance ):
        try:
            refresh = RefreshToken.for_user(instance)
            return {
                'user':{
                    'username': instance.username,
                    'email': instance.email,
                },
                'access': str(refresh.access_token),
                'refresh': str(refresh)
            }
        except Exception as e:
            return f'{e}, Ошибка при создании токена'


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh)}







class StrikeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Strike
        fields ='__all__'

class UserProfileListSerializer(serializers.ModelSerializer):
    total_strikes = serializers.SerializerMethodField()
    active_days = serializers.SerializerMethodField()
    last_strike = serializers.SerializerMethodField()
    strike_history = StrikeSerializer(source="strikes", many=True)

    class Meta:
        model = UserProfile
        fields = '__all__'


    def get_total_strikes(self, obj):
        return obj.strikes.count()

    def get_active_days(self, obj):
        return obj.strikes.filter(is_active=True).count()

    def get_last_strike(self, obj):
        last = obj.strikes.order_by('-date').first()
        return last.date if last else None


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields ='__all__'





class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields ='__all__'


class CategoryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields =['category_name']



class CategorySimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields =['category_name']




class CourseCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ['course_name','description','category','level','price','old_price','created_by','created_at','updated_at']



class CourseEDITSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ['course_name','description','category','level','price','old_price','created_by','created_at','updated_at']

class LessonSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = ['title','video_url','content']


class LessonListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = ['title','video_url','content','course']

class LessonDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = ['title','video_url','content','course']


class LessonCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = '__all__'



class LessonEDITSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields ='__all__'



class AssignmentListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Assignment
        fields = ['title','description','final_date',]

class AssignmentDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Assignment
        fields = ['title','description','final_date',]

class QuestionsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Questions
        fields = ['exam','text','option_1','option_2','option_3','option_4','wariant','course']



class ExamListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Exam
        fields = ['title','passing_score','duration','course_id']


class ExamDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Exam
        fields = ['title','passing_score','duration','course_id']


class CertificateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Certificate
        fields = ['student','course','issued_at','certificate_url','certificate_image']

class CertificateDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Certificate
        fields = ['student','course','issued_at','certificate_url','certificate_image']


class CourseReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = CourseReview
        fields = '__all__'





class CartSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cart
        fields = ['client_cart',]



class CartItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = CartItem
        fields = ['cart','lesson_cart','quantity_cart']





class CourseListSerializer(serializers.ModelSerializer):
    created_at = serializers.DateTimeField(format('%d-%m-%Y'))
    updated_at = serializers.DateTimeField(format('%d-%m-%Y'))
    avg_rating = serializers.SerializerMethodField()
    count_rating = serializers.SerializerMethodField()
    good_grate = serializers.SerializerMethodField()
    class Meta:
        model = Course
        fields = ['course_name','description','category',
                  'level','price','old_price','created_by',
                  'created_at','updated_at','avg_rating','count_rating','good_grate']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_count_rating(self, obj):
        return obj.get_count_rating()

    def get_good_grate(self, obj):
        return obj.get_good_grate()


class CourseDetailSerializer(serializers.ModelSerializer):
    course_lesson = LessonSimpleSerializer(read_only=True)
    category = CategorySimpleSerializer(read_only=True)
    avg_rating = serializers.SerializerMethodField()
    count_rating = serializers.SerializerMethodField()
    good_grate = serializers.SerializerMethodField()
    created_at = serializers.DateTimeField(format('%d-%m-%Y'))
    updated_at = serializers.DateTimeField(format('%d-%m-%Y'))
    class Meta:
        model = Course
        fields = ['course_name','description','category','course_lesson',
                  'level','price','old_price','created_by',
                  'created_at','updated_at','avg_rating',
                  'count_rating','good_grate']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_count_rating(self, obj):
        return obj.get_count_rating()

    def get_good_grate(self, obj):
        return obj.get_good_grate()


class CategoryDetailSerializer(serializers.ModelSerializer):
    course_category = CourseListSerializer(read_only=True,many=True)
    class Meta:
        model = Category
        fields = ['category_name', 'course_category']

from .views import *
from rest_framework import routers
from django.urls import path, include



router = routers.SimpleRouter()
router.register(r'user', UserProfileViewSet, basename='user'),
router.register(r'students', StudentViewSet, basename='students'),
router.register(r'teachers', TeacherViewSet, basename='teachers'),
router.register(r'review', CourseReviewViewSet, basename='review'),
router.register(r'cart', CartViewSet,  basename='cart'),
router.register(r'cart-item', CartItemViewSet,  basename='cart_item'),
router.register(r'strike', StrikeViewSet,  basename='strike_l'),


urlpatterns = [
    path('', include(router.urls)),

    path('category/',CategoryListAPIView.as_view(), name='category_list'),
    path('category/<int:pk>/',CategoryDetailAPIView.as_view(), name='category_detail'),

    path('course/', CourseListAPIView.as_view(), name='course_list'),
    path('course/<int:pk>/',CourseDetailAPIView.as_view(), name='course_detail'),
    path('course_create', CourseCreateAPIView.as_view(), name='course_create'),
    path('course_create/<int:pk>/', CourseEditAPIView.as_view(), name='course_create'),

    path('lesson/', LessonListAPIView.as_view(), name='lesson_list'),
    path('lesson/<int:pk>/',LessonDetailAPIView.as_view(), name='lesson_detail'),
    path('lesson_create', LessonCreateAPIView.as_view(), name='lesson_create'),
    path('lesson_create/<int:pk>/', LessonEditAPIView.as_view(), name='lesson_create'),

    path('exam/',ExamListAPIView.as_view(), name='exam_list'),
    path('exam/<int:pk>/',ExamDetailAPIView.as_view(), name='exam_detail'),
    path('exam_create', ExamCreateAPIView.as_view(), name='exam_create_cr'),
    path('exam_create/<int:pk>/', ExamEDITAPIView.as_view(), name='exam_create_ed'),

    path('certificate/', CertificateListAPIView.as_view(), name='certificate_list'),
    path('certificate/<int:pk>/', CertificateDetailAPIView.as_view(), name='certificate_detail'),
    path('certificat_create', CourseCreateAPIView.as_view(), name='certificat_create'),
    path('certificat_create/<int:pk>/', CourseEditAPIView.as_view(), name='lesson_createt'),

    path('questions/',QuestionsListAPIView.as_view(), name='questions_list'),
    path('questions/<int:pk>/',QuestionsDetailAPIView.as_view(), name='questions_detail'),

    path('assignment/',AssignmentListAPIView.as_view(), name='assignment_list'),
    path('assignment/<int:pk>/',AssignmentDetailAPIView.as_view(), name='assignment_detail'),

    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
]


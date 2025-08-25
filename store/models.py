from django.db import models
from phonenumber_field.modelfields import PhoneNumberField
from django .contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator
from datetime import timedelta





class UserProfile(AbstractUser):
    phone_number = PhoneNumberField(null=True, blank=True, region='KG')
    age = models.PositiveIntegerField(null=True, blank=True, validators=[MinValueValidator(16), MaxValueValidator(50)])
    full_name = models.CharField(max_length=27, blank=True, null=True)
    profile_picture = models.ImageField(upload_to='profile_pictures/', blank=True, null=True)
    ROLE_CHOICES = (
        ('student', 'student'),
        ('teacher', 'teacher'),

    )
    user_role = models.CharField(max_length=17, choices=ROLE_CHOICES, default='student')
    user_role = models.CharField(max_length=17, choices=ROLE_CHOICES, default='student')
    image = models.ImageField(upload_to='image/', null=True, blank=True)

    POL_CHOICES = (
        ('male', 'male'),
        ('woman', 'woman'),

    )
    pol_roles = models.CharField(max_length=16, choices=POL_CHOICES, default='male')

    def __str__(self):
        return f'{self.first_name}'

class Student(UserProfile):
     rezume = models.TextField(null=True, blank=True)

     def __str__(self):
         return f'{self.first_name}'






class Teacher(UserProfile):
    opt_teacher= models.PositiveSmallIntegerField(choices=[(i, str(i)) for i in range(1, 41)])

    def __str__(self):
        return f'{self.opt_teacher}'




class Category(models.Model):
    category_name = models.CharField(max_length=27)

    def __str__(self):
        return f'{self.category_name}'



class Course(models.Model):
    course_name = models.CharField(max_length=27)
    description = models.TextField(null=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='course_category')
    LEVEL_CHOICES = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
    ]
    level =models.CharField(max_length=27, choices=LEVEL_CHOICES, default='beginner')
    price =models.DecimalField(max_digits=10,decimal_places=2)
    old_price = models.DecimalField(max_digits=10, decimal_places=2,null=True,blank=True)
    video_url =models.FileField(null=True, blank=True)
    created_by =models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='created_by')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def get_avg_rating(self):
        ratings = self.course_review.all()
        if ratings.exists():
            return round(sum([i.rating for i in ratings]) / ratings.count(), 1 )
        return 0

    def get_count_rating (self):
        ratings = self.course_review.all()
        if ratings.exists():
            if ratings.count() > 3:
                return '1000+'
            return ratings.count()
            return 0

    def get_good_grate(self):
        ratings = self.course_review.all()
        if ratings.exists():
            total_people = 0
            for i in ratings:
               if i.rating > 3:
                 total_people +=1
            return  f'{(total_people * 100) / ratings.count()}%'

        return '0%'





    def __str__(self):
        return f'{self.course_name},{self.category}'



class Lesson(models.Model):
    title =models.CharField(max_length=100,null=True,blank=True)
    video_url =models.FileField(null=True, blank=True)
    content = models.TextField(null=True,blank=True)
    course =models.ForeignKey(Course,on_delete=models.CASCADE, related_name='course_lesson')
    due_date = models.DurationField(default=timedelta(minutes=45))



    def __str__(self):
        return f'{self.title}'


class Assignment(models.Model):
    title = models.CharField(null=True,blank=True,max_length=127)
    description =models.TextField(null=True,blank=True)
    LEVEL_CHOICESS = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
    ]
    level = models.CharField(max_length=27, choices=LEVEL_CHOICESS, default='beginner')
    final_date = models.DateField(null=True,blank=True)
    lesson =models.ForeignKey(Lesson,on_delete=models.CASCADE, related_name='lesson_assignment')
    type =models.CharField(max_length=100,null=True,blank=True)
    submitted =models.ForeignKey(UserProfile,related_name='students_assignment',on_delete=models.CASCADE)
    due_date = models.DurationField(default=timedelta(minutes=45))


    def __str__(self):
        return f'{self.title}'



class Exam(models.Model):
    title =models.CharField(null=True,blank=True,max_length=127)
    course_id =models.ForeignKey(Course,on_delete=models.CASCADE, related_name='course_exam')
    passing_score = models.PositiveSmallIntegerField()
    duration = models.DurationField(default=timedelta(minutes=60))

    def __str__(self):
        return f'{self.title}'


class Questions(models.Model):
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE,related_name='questions_exam')
    text = models.CharField(max_length=60)
    option_1 = models.CharField(max_length=27)
    option_2 = models.CharField(max_length=27)
    option_3 = models.CharField(max_length=27)
    option_4 = models.CharField(max_length=27)
    wariant = models.IntegerField(choices=[(i, str(i)) for i in range(1, 5)])
    course = models.ForeignKey(Course,on_delete=models.CASCADE, related_name='question')

    def __str__(self):
        return f'{self.text}'

class Certificate(models.Model):
    student =models.ForeignKey(Student, related_name='student_certificate',on_delete=models.CASCADE)
    course = models.ForeignKey(Course,on_delete=models.CASCADE, related_name='course_lessons')
    issued_at =models.DateTimeField(auto_now_add=True)
    certificate_url = models.URLField(null=True,blank=True)
    certificate_image = models.ImageField(upload_to='certificate_image/', null=True, blank=True)

    def __str__(self):
        return f'{self.course}'


class CourseReview(models.Model):
    user_id =models.ForeignKey(UserProfile,related_name='user_review',on_delete=models.CASCADE)
    course_id = models.ForeignKey(Course,on_delete=models.CASCADE, related_name='course_review')
    rating =models.IntegerField(choices=[(i, str(i)) for i in range(1, 6)])
    comment = models.TextField(null=True, blank=True)

    def __str__(self):
        return f'{self.user_id},{self.rating}'


class Strike(models.Model):
    student = models.ForeignKey(UserProfile, related_name="strikes",on_delete=models.CASCADE)
    date = models.DateField()
    is_active = models.BooleanField(default=True)

    class Meta:
        unique_together = ('student', 'date')
        ordering = ['-date']

class Cart(models.Model):
    client_cart = models.ForeignKey(UserProfile,related_name='client_cart',on_delete=models.CASCADE)


    def __str__(self):
       return str(self.client_cart)


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, related_name='cart', on_delete=models.CASCADE,)
    lesson_cart = models.ForeignKey(Lesson,related_name='product_cart',on_delete=models.CASCADE)
    quantity_cart =models.PositiveSmallIntegerField(default=1)

    def __str__(self):
        return str(self.lesson_cart)

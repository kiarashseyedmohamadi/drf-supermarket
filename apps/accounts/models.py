from django.db import models
from django.contrib.auth.models import AbstractBaseUser,PermissionsMixin,BaseUserManager
from django.utils import timezone
from django.contrib.auth.models import Group, Permission
#==================================================================================================================================== 

class CustomUserManager(BaseUserManager):
    
    def create_user(self,mobile_number,active_code,password=None):
        
        if not mobile_number:
            raise ValueError("شماره موبایل باید وارد شود")
        
        user=self.model(mobile_number=mobile_number,active_code=active_code)
        user.set_password(password)
        user.save(using=self._db)
        return user
    
    #--------------------------------------------------------------------------------------------------------------------------------
    
    def create_superuser(self,mobile_number,email,name,family,password):
        if not password:
            raise ValueError("پسورد باید وارد شود")
        
        user = self.model( mobile_number=mobile_number,email=email, name=name,family=family,is_active=True,is_staff=True,is_superuser=True)
        
        user.set_password(password)
        user.save(using=self._db)
        return user


#====================================================================================================================================


class CustomUser(AbstractBaseUser,PermissionsMixin):
    mobile_number = models.CharField(max_length=11,unique=True,verbose_name='شماره موبایل')
    email = models.EmailField(max_length=200,blank=True,verbose_name='ایمیل')
    name = models.CharField (max_length= 50,blank=True,verbose_name='نام')
    family = models.CharField (max_length= 50,blank=True,verbose_name='نام خانوادگی')
    GENDER_CHOICES = ((True,'مرد'),(False,'زن'))
    gender = models.BooleanField(choices=GENDER_CHOICES,blank=True,null=True,verbose_name='جنسیت')
    register_date = models.DateField(default=timezone.now,verbose_name='تاریخ ثبت نام')
    is_active = models.BooleanField(default=False)
    active_code = models.CharField(max_length=100,null=True,blank=True)
    is_staff = models.BooleanField(default=False)


    groups = models.ManyToManyField(
    Group,
    related_name='customuser_set',
    blank=True,
)

    user_permissions = models.ManyToManyField(
        Permission,
        related_name='customuser_set',
        blank=True,
)

    
    USERNAME_FIELD = 'mobile_number'
    REQUIRED_FIELDS = ['email','name','family']
    
    objects = CustomUserManager()
    
    def __str__(self):
        return self.name +" "+self.family
    
#====================================================================================================================================

class Customer(models.Model):
    user = models.OneToOneField(CustomUser,on_delete=models.CASCADE,primary_key=True)
    phone_number = models.CharField(max_length=11,null=True,blank=True)
    address = models.TextField(null=True,blank=True)
    
    def __str__(self):
        return f'{self.user}'

#====================================================================================================================================

class VerificationCode(models.Model):
    mobile_number = models.CharField(max_length=11)
    code = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True) 
    
    def __str__(self):
        return f"{self.mobile_number} - {self.code}"
    
#====================================================================================================================================




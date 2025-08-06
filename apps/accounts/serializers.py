from rest_framework import serializers
from .models import CustomUser,Customer
import random
import re

 #-------------------------------------------------------------------------------------------------------------------------------------      

class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ['mobile_number']

    def validate_mobile_number(self, value):
        if len(value) != 11 or not value.isdigit():
            raise serializers.ValidationError("شماره موبایل باید 11 رقم و فقط عدد باشد.")
        return value

    def create(self, validated_data):
        active_code = str(random.randint(10000, 99999))
        user = CustomUser.objects.create( mobile_number = validated_data['mobile_number'], active_code= active_code)
        print(f"کد فعال‌سازی برای {user.mobile_number}: {active_code}")  
        return user

 #-------------------------------------------------------------------------------------------------------------------------------------      
        
class VerifyCode_register_Serializer(serializers.Serializer):
    mobile_number = serializers.CharField(max_length=11)
    active_code = serializers.CharField(max_length=5)
    
    def validate_mobile_number(self, value):
        if len(value) != 11 or not value.isdigit():
            raise serializers.ValidationError("شماره موبایل باید 11 رقم و فقط عدد باشد.")
        return value
    
    def validate_active_code(self, value):
        if len(value) != 5 or not value.isdigit():
            raise serializers.ValidationError("کد فعال‌سازی باید 5 رقم باشد.")
        return value

#-------------------------------------------------------------------------------------------------------------------------------------      
 
class LoginSerializer(serializers.Serializer):
    mobile_number = serializers.CharField()
    password = serializers.CharField(write_only=True)
    
    def validate_mobile_number(self,value):
        if len(value)!=11 or not value.isdigit():
            raise serializers.ValidationError({"mobile_number":"شماره موبایل باید 11 رقم و فقط عدد باشد."})
        return value
    
    def validate(self,data):
        
        if not data.get('password'):
            raise serializers.ValidationError({"password": "رمز عبور ارسال نشده است."})
        
        if len (data['password']) < 8:
            raise serializers.ValidationError({"password":"رمز عبور باید حداقل ۸ کاراکتر باشد."})
        
        
        if data['password'].isdigit():
            raise serializers.ValidationError({"password":"رمز عبور نباید فقط شامل عدد باشد."})
        
        
        if not  re.search(r'[A-Z]',data['password']):
            raise serializers.ValidationError({"password":"رمز عبور باید حداقل یک حرف بزرگ انگلیسی داشته باشد."})
        
        
        if not  re.search(r'[a-z]',data['password']):
            raise serializers.ValidationError({"password":"رمز عبور باید حداقل یک حرف کوچک انگلیسی داشته باشد."})
        
        
        if not  re.search(r'[0-9]',data['password']):
            raise serializers.ValidationError({"password":"رمز عبور باید حداقل یک عدد داشته باشد."})
        
        
        if not  re.search(r'[_\W]',data['password']):
            raise serializers.ValidationError({"password":"رمز عبور باید حداقل یک علامت خاص (مثل !@#$%) داشته باشد."})
        
        return data

#-------------------------------------------------------------------------------------------------------------------------------------      
 
class ChangePasswordSerializer(serializers.Serializer): 
    old_password = serializers.CharField(required=True)
    new_password = serializers.CharField(required=True)
    re_new_password = serializers.CharField(required=True)
    
    def validate(self, data):
        if data['new_password'] != data['re_new_password']:
            raise serializers.ValidationError("رمز جدید با تکرار آن مطابقت ندارد.")
        return data          

#-------------------------------------------------------------------------------------------------------------------------------------  

class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = ['user', 'phone_number', 'address']

#-------------------------------------------------------------------------------------------------------------------------------------  

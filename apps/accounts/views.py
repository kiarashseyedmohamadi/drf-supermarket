from rest_framework.views import APIView
from .serializers import *
from rest_framework.response import Response
from rest_framework import status
from .models import CustomUser,VerificationCode
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import TokenAuthentication
from random import randint
from django.utils import timezone
from datetime import timedelta

#------------------------------------------------------------------------------------------------------------------------------

class RegisterView(APIView):
      def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            return Response({'message': 'کد فعال‌سازی ارسال شد.'}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#------------------------------------------------------------------------------------------------------------------------------

class VerifyView(APIView):
    def post(self, request):
        serializer = VerifyCode_register_Serializer(data=request.data)
        if serializer.is_valid():
            data = serializer.validated_data
            user = CustomUser.objects.filter(active_code=data['active_code'], mobile_number=data['mobile_number']).first()
            if user:
                user.is_active = True
                user.active_code = ''
                user.save()
                return Response({'detail': 'حساب فعال شد.'}, status=status.HTTP_200_OK)
            else:
                return Response({'detail': 'کد فعال‌سازی اشتباه است.'}, status=status.HTTP_400_BAD_REQUEST)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#------------------------------------------------------------------------------------------------------------------------------

class LoginView(APIView):
    def post(self,request):
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid():
            data = serializer.validated_data
            mobile_number=data['mobile_number']
            password=data['password']
            user=authenticate(request,mobile_number=mobile_number,password=password)
            
            
            if user is not None:
                token,created = Token.objects.get_or_create(user=user)
                return Response({"message":"ورود با موفقیت انجام شد", "token": token.key}, status=status.HTTP_200_OK)
            else:
                return Response({"error": "شماره موبایل یا رمز عبور اشتباه است."},status=status.HTTP_401_UNAUTHORIZED)
            
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
#------------------------------------------------------------------------------------------------------------------------------

class LogoutView(APIView):  
        authentication_classes = [TokenAuthentication]
        permission_classes = [IsAuthenticated]
        def post(self,request):
            request.user.auth_token.delete()
            return Response({"message": "خروج موفقیت‌آمیز بود"})

#------------------------------------------------------------------------------------------------------------------------------           

class ChangePasswordView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]  
    
    def post(self, request):
        serializer = ChangePasswordSerializer(data=request.data)
        if serializer.is_valid():
            user = request.user
            if not user.check_password(serializer.validated_data['old_password']):
                return Response({"error": "رمز فعلی اشتباه است."}, status=status.HTTP_400_BAD_REQUEST)
            
            user.set_password(serializer.validated_data['new_password'])
            user.save()
            return Response({"message": "رمز عبور با موفقیت تغییر کرد."}, status=status.HTTP_200_OK)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#------------------------------------------------------------------------------------------------------------------------------           


           
from django.test import TestCase
from rest_framework.test import APITestCase
from .models import *
from django.urls import reverse
from rest_framework.authtoken.models import Token

#-----------------------------------------------

class RegisterTest(APITestCase): 
    
    def test_register_success(self):
        url = reverse('accounts:register')
        data = {'mobile_number':'09121009090'}
        response=self.client.post(url,data)
        self.assertEqual(response.status_code,201)
        self.assertIn('message',response.data)
        self.assertEqual(response.data['message'], "کد فعال‌سازی ارسال شد.")
        

#-----------------------------------------------

class VerifyTest(APITestCase): 
    def setUp(self):
        self.user = CustomUser.objects.create_user(mobile_number='09121009090',active_code='12345',password='testpassword')  


    def test_verify_success(self):
        url = reverse('accounts:verify')
        data = {'mobile_number':'09121009090','active_code':'12345'}
        response=self.client.post(url,data)
        self.assertEqual(response.status_code,200)
        self.assertIn('detail',response.data)
        self.assertEqual(response.data['detail'], "حساب فعال شد.")
    
    
    def test_verify_wrong_code(self):
        url = reverse('accounts:verify')
        data = {'mobile_number': '09121009090', 'active_code': '00000'}
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, 400)
        self.assertIn('detail', response.data)
        self.assertEqual(response.data['detail'], 'کد فعال‌سازی اشتباه است.')


    def test_verify_invalid_data(self):
        url = reverse('accounts:verify')
        data = {'mobile_number': '0912', 'active_code': 'abc'}
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, 400)
        self.assertIn('mobile_number', response.data)
        self.assertIn('active_code', response.data)
        
#-----------------------------------------------      
        
class LoginTest(APITestCase):
    def setUp(self):
        self.user = CustomUser.objects.create_user(mobile_number='09121009090',active_code='12345',password='12345Aa@12345Aa@') 
        self.user.is_active = True
        self.user.save()
     
    
    def test_login_success(self):
        url = reverse('accounts:login')
        data = {'mobile_number':'09121009090','password':'12345Aa@12345Aa@'}
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, 200)
        self.assertIn("message", response.data)
        self.assertIn(response.data['message'],"ورود با موفقیت انجام شد")
        self.assertIn("token", response.data)
        
        
        
    def test_login_unsuccess(self):
        url = reverse('accounts:login')
        data = {'mobile_number':'0912','password':'12345'}
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, 400)
        self.assertIn("mobile_number", response.data)  
        self.assertIn("شماره موبایل باید 11 رقم و فقط عدد باشد.", str(response.data["mobile_number"]))
        
        
        
    def test_login_invalid(self):
        url = reverse('accounts:login')
        data = {'mobile_number':'09121202121','password':'12345Zz#12345Zz#'}
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, 401)
        self.assertIn("error", response.data)
        self.assertIn("شماره موبایل یا رمز عبور اشتباه است.", response.data["error"])


#-----------------------------------------------  

class LogoutTest(APITestCase): 
    def setUp(self):
        self.user = CustomUser.objects.create_user(mobile_number='09121009090',active_code='12345',password='12345Aa@12345Aa@') 
        self.user.is_active = True
        self.user.save()
        self.token = Token.objects.create(user=self.user)
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)
    
    def test_logout(self):
        url = reverse('accounts:logout')
        response = self.client.post(url)
        self.assertEqual(response.status_code, 200)
        self.assertIn("message", response.data)
        self.assertIn("خروج موفقیت‌آمیز بود", response.data["message"])
        
        self.assertFalse(Token.objects.filter(user=self.user).exists())
        
#-----------------------------------------------  

class ChangePasswordTest(APITestCase):
     def setUp(self):
        self.user = CustomUser.objects.create_user(mobile_number='09121009090',active_code='12345',password='12345Aa@12345Aa@') 
        self.user.is_active = True
        self.user.save()
        self.token = Token.objects.create(user=self.user)
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)
        
        
     def test_changePassword(self):
        url = reverse('accounts:change-password')
        data = {'old_password': '12345Aa@12345Aa@','new_password': 'NewPassword123@','re_new_password': 'NewPassword123@'}
        response = self.client.post(url,data)
        self.assertEqual(response.status_code, 200)
        self.assertIn("message", response.data)
        self.assertIn("رمز عبور با موفقیت تغییر کرد.", response.data["message"])
        
        
     def test_invalid_password(self):
        url = reverse('accounts:change-password')
        data = {'old_password': '12345Aa@12345Aa@','new_password': 'NewPass123@','re_new_password': 'WrongPass123$'}
        response = self.client.post(url,data)
        self.assertEqual(response.status_code, 400)
        self.assertIn("non_field_errors", response.data)
        self.assertIn("رمز جدید با تکرار آن مطابقت ندارد.", response.data["non_field_errors"])
        
        
     def test_wrong_old_password(self):
        url = reverse('accounts:change-password')
        data = {'old_password': 'WrongOldPass123!','new_password': 'NewPass123@','re_new_password': 'NewPass123@'}
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, 400)
        self.assertIn("error", response.data)
        self.assertIn("رمز فعلی اشتباه است.", response.data["error"])

#-----------------------------------------------  
        
        
        
        
        
        
        
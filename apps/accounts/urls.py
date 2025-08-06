from django.urls import path
from .import views 

app_name = 'accounts'
urlpatterns = [
    path('register/',views.RegisterView.as_view(), name='register'),
    path('verify/',views.VerifyView.as_view(), name='verify'),
    path('login/',views.LoginView.as_view(), name='login'),
    path('logout/',views.LogoutView.as_view(), name='logout'),
    path('change-password/',views.ChangePasswordView.as_view(), name='change-password'),
    # path('send-code/', views.SendCodeView.as_view(), name='send-code'),
    # path('verify-code/', views.VerifyCodeView.as_view(), name='verify-code'),
 
    
]
 
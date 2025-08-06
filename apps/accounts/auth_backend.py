from django.contrib.auth import get_user_model
from django.contrib.auth.backends import ModelBackend  

UserModel = get_user_model()

class MobileBackend(ModelBackend):
    def authenticate(self, request, mobile_number=None, password=None, **kwargs):
        if mobile_number is None or password is None:
            return None

        try:
            user = UserModel.objects.get(mobile_number=mobile_number)
        except UserModel.DoesNotExist:
            return None

        if user.check_password(password) and self.user_can_authenticate(user):
            return user

        return None

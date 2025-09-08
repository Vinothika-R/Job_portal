from django.contrib.auth.backends import BaseBackend
from account.models import User
from empaccount.models import EmpUser

class MultiUserModelBackend(BaseBackend):
    def authenticate(self, request, password=None, email=None, **kwargs):
        # Normalise: Django always sends username for the identifier
        # identifier = email or username
        # print("Authenticating with:", identifier)

        # if not identifier or not password:
        #     return None

        # 1️⃣ Check JobSeeker
        try:
            user = User.objects.get(email=email)

            if user.check_password(password):
                print("JobSeeker password match")
                return user
            else:
                print("JobSeeker password mismatch")
        except User.DoesNotExist:
            print("JobSeeker not found")

        # 2️⃣ Check Employer
        try:
            emp_user = EmpUser.objects.get(email=email)
            
            if emp_user.check_password(password):
                print("Employer password match")
                return emp_user
            else:
                print("Employer password mismatch")
        except EmpUser.DoesNotExist:
            print("Employer not found")
        return None

    def get_user(self, user_id):
        try:
            return User.objects.get(pk=user_id)
        except User.DoesNotExist:
            try:
                return EmpUser.objects.get(pk=user_id)
            except EmpUser.DoesNotExist:
                return None

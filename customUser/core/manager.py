from django.contrib.auth.base_user import BaseUserManager

class UserManager(BaseUserManager):

    def create_user(self):
        pass
    def create_superuser(self):
        pass
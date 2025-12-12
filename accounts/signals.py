from django.contrib.auth.signals import user_logged_in, user_logged_out
from django.dispatch import receiver
from .models import UserActivity

@receiver(user_logged_in)
def on_login(sender, user, request, **kwargs):
    UserActivity.objects.create(user=user, action='login', ip=request.META.get('REMOTE_ADDR',''))

@receiver(user_logged_out)
def on_logout(sender, user, request, **kwargs):
    if user:
        UserActivity.objects.create(user=user, action='logout', ip=request.META.get('REMOTE_ADDR',''))

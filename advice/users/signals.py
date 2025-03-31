from django_rest_passwordreset.signals import reset_password_token_created, post_password_reset
from django.dispatch import receiver
from django.urls import reverse
from django.core.mail import send_mail
from django.conf import settings

@receiver(reset_password_token_created)
def password_reset_token_created(sender, instance, reset_password_token, *args, **kwargs):
    email_plaintext_message = f"Ваш код для сброса пароля: {reset_password_token.key}"
    
    send_mail(
        "Сброс пароля",
        email_plaintext_message,
        settings.EMAIL_HOST_USER,
        [reset_password_token.user.email],
        fail_silently=False,
    )
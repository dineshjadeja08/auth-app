from django.core.management.base import BaseCommand
from django.utils import timezone
from accounts.models import PasswordResetOTP

class Command(BaseCommand):
    help = 'Clean up expired OTPs from the database'

    def handle(self, *args, **options):
        # Delete all expired and used OTPs
        expired_count = PasswordResetOTP.objects.filter(expires_at__lt=timezone.now()).count()
        used_count = PasswordResetOTP.objects.filter(is_used=True).count()
        
        PasswordResetOTP.objects.filter(expires_at__lt=timezone.now()).delete()
        PasswordResetOTP.objects.filter(is_used=True).delete()
        
        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully cleaned up {expired_count} expired and {used_count} used OTPs'
            )
        )
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from allauth.socialaccount.models import SocialApp
from django.contrib.sites.models import Site

if not SocialApp.objects.filter(provider='google').exists():
    site = Site.objects.first()
    app = SocialApp.objects.create(
        provider='google',
        name='Google',
        client_id='PLACEHOLDER_CLIENT_ID',
        secret='PLACEHOLDER_SECRET'
    )
    app.sites.add(site)
    print("Created placeholder Google SocialApp")
else:
    print("Google SocialApp already exists")

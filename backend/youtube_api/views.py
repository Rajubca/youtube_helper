from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from allauth.socialaccount.models import SocialToken, SocialApp
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from django.core.cache import cache
import logging

logger = logging.getLogger(__name__)

class ConnectChannelView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        # Check if user has a google account connected
        has_account = SocialToken.objects.filter(account__user=request.user, account__provider='google').exists()
        return Response({'connected': has_account})

class ChannelStatsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user

        # 1. Try to get data from Redis cache
        cache_key = f"channel_stats_{user.id}"
        cached_stats = cache.get(cache_key)

        if cached_stats:
            return Response(cached_stats)

        # 2. If not in cache, fetch from YouTube API
        try:
            social_token = SocialToken.objects.filter(account__user=user, account__provider='google').first()
            if not social_token:
                return Response({'error': 'No YouTube account connected'}, status=400)

            try:
                app = SocialApp.objects.get(provider='google')
            except SocialApp.DoesNotExist:
                 return Response({'error': 'Google SocialApp not configured in admin'}, status=500)

            creds = Credentials(
                token=social_token.token,
                refresh_token=social_token.token_secret,
                token_uri='https://oauth2.googleapis.com/token',
                client_id=app.client_id,
                client_secret=app.secret,
                scopes=['https://www.googleapis.com/auth/youtube.readonly']
            )

            youtube = build('youtube', 'v3', credentials=creds)

            # Fetch 'mine' channel
            request_yt = youtube.channels().list(
                part='snippet,statistics',
                mine=True
            )
            response = request_yt.execute()

            if 'items' not in response or len(response['items']) == 0:
                 return Response({'error': 'No channel found for this user'}, status=404)

            channel = response['items'][0]
            stats = {
                'title': channel['snippet']['title'],
                'thumbnail': channel['snippet']['thumbnails']['default']['url'],
                'subscriberCount': channel['statistics']['subscriberCount'],
                'viewCount': channel['statistics']['viewCount'],
                'videoCount': channel['statistics']['videoCount']
            }

            # 3. Cache the result for 5 minutes (300 seconds)
            cache.set(cache_key, stats, timeout=300)

            return Response(stats)

        except Exception as e:
            logger.error(f"Error fetching YouTube stats: {e}")
            return Response({'error': str(e)}, status=500)

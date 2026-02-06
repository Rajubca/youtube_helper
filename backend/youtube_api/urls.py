from django.urls import path
from .views import ChannelStatsView, ConnectChannelView

urlpatterns = [
    path('connect/', ConnectChannelView.as_view(), name='connect_channel'),
    path('stats/', ChannelStatsView.as_view(), name='channel_stats'),
]

from django.urls import path
from .views import (
    XonaListCreateAPIView, KursListCreateAPIView,
)

urlpatterns = [
    path('xonalar/', XonaListCreateAPIView.as_view(), name='xonalar-list'),
    path('kurslar/', KursListCreateAPIView.as_view(), name='kurslar-list')
]

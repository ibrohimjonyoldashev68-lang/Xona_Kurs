from django.shortcuts import render
from rest_framework import generics
from .models import Xona,Kurs
from .serializer import XonaSerializer, KursSerializer


class XonaListCreateAPIView(generics.ListCreateAPIView):
    queryset = Xona.objects.all()
    serializer_class = XonaSerializer


class KursListCreateAPIView(generics.ListCreateAPIView):
    queryset = Kurs.objects.all().order_by('-id')
    serializer_class = KursSerializer
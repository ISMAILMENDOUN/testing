from django.shortcuts import render
from rest_framework import generics, viewsets
from .models import MenuItem
from .serializers import MenuItemSerializer
from rest_framework.permissions import IsAuthenticated 
from rest_framework.authentication import TokenAuthentication
# Create your views here.

class MenuItemsView(viewsets.ModelViewSet):
    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

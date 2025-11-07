from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import MenuItemsView
router = DefaultRouter() 
router.register(r'menu-items', MenuItemsView, basename = "test")
urlpatterns = router.urls
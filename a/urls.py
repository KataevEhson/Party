from rest_framework.routers import DefaultRouter
from django.contrib import admin
from django.urls import path, include
from .views import *



router = DefaultRouter()
router.register('category', CategoryViewSet)

router.register('party', PartyViewSet)

router.register('booking', BookingViewSet)





urlpatterns = [

    path('', include(router.urls))

]




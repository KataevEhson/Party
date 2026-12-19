from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework.viewsets import ModelViewSet
from .serializers import *
from .models import *







class CategoryViewSet(ModelViewSet):
    permission_classes = [IsAuthenticated, IsAdminUser]

    queryset = Category.objects.all()
    serializer_class = CategorySerializers






class PartyViewSet(ModelViewSet):
    permission_classes = [IsAuthenticated, IsAdminUser]

    queryset = Party.objects.all()
    serializer_class = PartySerializers





class BookingViewSet(ModelViewSet):

    permission_classes = [IsAuthenticated]

    queryset = Booking.objects.all()
    serializer_class = BookingSerializers















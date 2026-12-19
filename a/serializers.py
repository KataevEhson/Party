from .models import *
from rest_framework.serializers import ModelSerializer





class CategorySerializers(ModelSerializer):
    class Meta:
        model = Category
        fields = ['name']



class PartySerializers(ModelSerializer):
    class Meta:
        model = Party
        fields = ['title', 'description', 'category', 'location', 'price', 'total_tickets']


    def to_representation(self, instance):
        data = super().to_representation(instance)

        if instance.category:
            data['category' ] = instance.category.name
        return data



class BookingSerializers(ModelSerializer):
    class Meta:
        model = Booking
        fields = ['user', 'party', 'quantity']

    def to_representation(self, instance):
        data = super().to_representation(instance)

        if instance.user:
            data['user' ] = instance.user.username

        if instance.party:
            data['party'] = instance.party.title

        return data


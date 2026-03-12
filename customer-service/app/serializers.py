from rest_framework import serializers
from .models import Customer, Address, Job


class AddressSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Address
        fields = '__all__'
        read_only_fields = ('customer',)


class JobChoiceSerializer(serializers.Serializer):
    value   = serializers.CharField()
    display = serializers.CharField()


class CustomerSerializer(serializers.ModelSerializer):
    addresses    = AddressSerializer(many=True, read_only=True)
    job_display  = serializers.CharField(source='get_job_display', read_only=True)

    class Meta:
        model  = Customer
        fields = '__all__'

from rest_framework import serializers
from Authentication.models import CustomUser
from .models import ProviderProfile


class ProviderRegistrationSerializer(serializers.ModelSerializer):

    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)
    confirm_password = serializers.CharField(write_only=True)

    first_name = serializers.CharField(write_only=True)
    last_name = serializers.CharField(write_only=True)
    phone_number = serializers.CharField(write_only=True)

    class Meta:
        model = ProviderProfile
        fields = [
            'email',
            'password',
            'confirm_password',
            'first_name',
            'last_name',
            'phone_number',
            'specialization',
            'qualification',
            'experience',
            'clinic_address',
        ]

    def validate(self, attrs):
        if attrs['password'] != attrs['confirm_password']:
            raise serializers.ValidationError({
                'confirm_password': 'Passwords do not match.'
            })

        return attrs

    def create(self, validated_data):
        validated_data.pop('confirm_password')

        first_name = validated_data.pop('first_name')
        last_name = validated_data.pop('last_name')
        phone_number = validated_data.pop('phone_number')

        password = validated_data.pop('password')
        email = validated_data.pop('email')

        user = CustomUser.objects.create_user(
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name,
            phone_number=phone_number
        )

        provider = ProviderProfile.objects.create(
            user=user,
            **validated_data
        )

        return provider
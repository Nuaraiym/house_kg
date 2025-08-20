from rest_framework import serializers
from .models import *
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username', 'email', 'password',
                  'phone_number', 'role']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }



class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }




class UserProfileSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username','password','email','phone_number','role']

class UserProfileDetailSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name','last_name']

class UserProfileSimpleSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['role',]

class PropertySerializers(serializers.ModelSerializer):
    seller = UserProfileDetailSerializers()
    created_at = serializers.DateTimeField(format('%d-%m-%Y , %H:%M'))
    class Meta:
        model = Property
        fields = ['id','title','description','property_type','region','city','district','address',
                  'area','price','design','rooms','floor','total_floors','condition',
                  'documents','seller','created_at','seller']

class PropertyDetailSerializers(serializers.ModelSerializer):
    class Meta:
        model = Property
        fields = ['images']

class PropertySimpleSerializers(serializers.ModelSerializer):
    seller = UserProfileDetailSerializers()
    class Meta:
        model = Property
        fields = ['design','rooms','floor','images','city','seller','documents']


class ImagesSerializers(serializers.ModelSerializer):
    property = PropertySimpleSerializers()
    property_images = PropertyDetailSerializers()
    class Meta:
        model = Images
        fields = ['property','property_images','house_images','property','property_images']


class ReviewSerializers(serializers.ModelSerializer):
    author = UserProfileSimpleSerializers()
    seller = UserProfileDetailSerializers()
    property = PropertySimpleSerializers()
    created_at = serializers.DateTimeField(format('%d-%m-%Y , %H:%M'))
    class Meta:
        model = Review
        fields = ['author','seller','property','rating','comment','created_at','author']

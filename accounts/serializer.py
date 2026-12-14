from rest_framework import serializers

from accounts.models import CustomUser

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    confirm_password = serializers.CharField(write_only=True)
    class Meta:
        model = CustomUser
        
        fields = ['id', 'email', 'first_name', 'last_name', 'password','phone_number', 'confirm_password']
    def validate_email(self, data):
        if CustomUser.objects.filter(email=data).first():
            raise serializers.ValidationError('Email already Exist')
        return data
    
    def validate(self, attrs):
        # data = super().validate(attrs)
        if attrs['password'] != attrs['confirm_password']:
            raise serializers.ValidationError('Password does not match')
        return super().validate(attrs)

    def create(self, validated_data):
        validated_data.pop('confirm_password')
        password = validated_data.pop('password')

        new_user = CustomUser.objects.create(**validated_data)
        new_user.set_password(password)
        new_user.save()
        return new_user

class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        exclude = ['password']
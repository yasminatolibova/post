from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Reel

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=['id', 'username']


class ReelSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    views_count=serializers.SerializerMethodField()
    likes_count = serializers.SerializerMethodField()

    class Meta:
        model = Reel
        fields = ['id', 'user', 'video', 'content', 'is_public', 'tags', 'created_at', 'likes_count', 'views_count']


    def get_view_count(self, obj):
        return obj.views_count()

    def get_likes_count(self, obj):
        return obj.likes.count()
    
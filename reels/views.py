from django.shortcuts import render

# Create your views here.
from rest_framework.viewsets import ModelViewSet
from django.db.models import Q
from .models import Reel
from .serializers import ReelSerializer
from .permissions import IsOwnerOrReadOnly
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

class ReelViewSet(ModelViewSet):
    serializer_class=ReelSerializer
    permission_classes = [IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]

    def get_queryset(self):
        user = self.request.user

        
        if not user.is_authenticated:
            return Reel.objects.filter(is_public=True)

        
        return Reel.objects.filter(
            Q(is_public=True) | Q(user=user)
        )

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

    filter_backends = [
        DjangoFilterBackend,  
        SearchFilter,         
        OrderingFilter,      
     ]
    
     
    filterset_fields = ['user']

    
    search_fields = ['tags', 'user']
   
    ordering_fields = ['created_at', 'views_count', 'likes_count']
    ordering = ['-created_at']  
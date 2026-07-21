from django.shortcuts import render
from rest_framework import viewsets
from .models import Cafe
from .models import Barrio
from .models import Reviewer
from .models import Review
from .serializers import CafeSerializer
from .serializers import BarrioSerializer
from .serializers import ReviewerSerializer
from .serializers import ReviewSerializer

# Create your views here.
class CafeViewSet(viewsets.ModelViewSet):
        # 1. queryset: Defines the collection of objects that this
        #    viewset will operate on. We'll get all cafes, ordered by rating.
        queryset = Cafe.objects.all().order_by('-rating')
        
        # 2. serializer_class: Tells the viewset which serializer to use
        #    when converting the Cafe objects to JSON.
        serializer_class = CafeSerializer

class BarrioViewSet(viewsets.ModelViewSet):
        
        queryset = Barrio.objects.all().order_by('comuna')
        serializer_class = BarrioSerializer

class ReviewerViewSet(viewsets.ModelViewSet):
        
        queryset = Reviewer.objects.all().order_by('-join_date')
        serializer_class = ReviewerSerializer

class ReviewViewSet(viewsets.ModelViewSet):
        queryset = Review.objects.all()
        serializer_class = ReviewSerializer
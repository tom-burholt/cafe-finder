from django.shortcuts import render
from rest_framework.decorators import action
from rest_framework import viewsets
from .models import Cafe
from .models import Barrio
from .models import Reviewer
from .models import Review
from .serializers import CafeSerializer
from .serializers import BarrioSerializer
from .serializers import ReviewerSerializer
from .serializers import ReviewSerializer


class CafeViewSet(viewsets.ModelViewSet):

        queryset = Cafe.objects.all().order_by('-rating')
        serializer_class = CafeSerializer
        
        @action(detail=True, methods=['get'])
        def recommend(self, request, pk):
                cafe = self.get_object()
                cafe.recommendation_count += 1
                cafe.save()
                return Response(status=204)


class BarrioViewSet(viewsets.ModelViewSet):
        
        queryset = Barrio.objects.all().order_by('comuna')
        serializer_class = BarrioSerializer

class ReviewerViewSet(viewsets.ModelViewSet):
        
        queryset = Reviewer.objects.all().order_by('-join_date')
        serializer_class = ReviewerSerializer

class ReviewViewSet(viewsets.ModelViewSet):
        queryset = Review.objects.all()
        serializer_class = ReviewSerializer
from django.shortcuts import render
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import F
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

        @action(detail=True, methods=['get','post'])
        def recommend(self, request, pk):
                cafe = self.get_object()
                cafe.recommendation_count = F('recommendation_count') + 1
                cafe.save()
                cafe.refresh_from_db()
                return Response({"message": f"Recommended {cafe.name}.", "Count": cafe.recommendation_count,})

        @action(detail=False, methods=['get'])
        def top_rated(self, request):
                cafes = Cafe.objects.filter(rating=5) 
                serializer = self.get_serializer(cafes, many=True) 
                return Response(serializer.data)


class BarrioViewSet(viewsets.ModelViewSet):
        queryset = Barrio.objects.all().order_by('comuna')
        serializer_class = BarrioSerializer

class ReviewerViewSet(viewsets.ModelViewSet):
        queryset = Reviewer.objects.all().order_by('-join_date')
        serializer_class = ReviewerSerializer

class ReviewViewSet(viewsets.ModelViewSet):
        queryset = Review.objects.all()
        serializer_class = ReviewSerializer
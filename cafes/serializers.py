from rest_framework import serializers
from .models import Cafe
from .models import Barrio
from .models import Reviewer
from .models import Review

class CafeSerializer(serializers.ModelSerializer):
    summary = serializers.SerializerMethodField()
    class Meta:
        model = Cafe
        fields = ['id', 'name', 'barrio', 'address', 'rating', 'notes','has_good_medialunas', 'summary','recommendation_count']

    def get_summary(self, obj):
        return f"{obj.name} is a {obj.rating}-star cafe."
        

class BarrioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Barrio
        fields = ['barrio_name','comuna']

class ReviewerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reviewer
        fields = ['name','join_date']


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:   
        model = Review
        fields = ['id', 'cafe', 'reviewer', 'comment', 'rating']
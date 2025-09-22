from rest_framework import serializers
from .models import PgeDocument

class PgeDocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = PgeDocument
        fields = '__all__'
from rest_framework import serializers

from bboard.models import Rubric


class RubricSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rubric
        # fields = '__all__'
        fields = ('id', 'name')

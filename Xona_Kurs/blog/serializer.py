from rest_framework import serializers
from .models import Xona,Kurs

class XonaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Xona
        fields = "__all__"

    def validate_capacity(self, value):
        if value < 1:
            raise serializers.ValidationError("Xona sig‘imi 0 yoki manfiy bo‘lishi mumkin emas.")
        return value


class KursSerializer(serializers.ModelSerializer):
    class Meta:
        model = Kurs
        fields = "__all__"

    def validate_narx(self, value):
        if value < 0:
            raise serializers.ValidationError("Narx manfiy bo‘lishi mumkin emas.")
        return value
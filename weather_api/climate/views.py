from rest_framework.views import APIView
from rest_framework.response import Response
from .models import ClimateData
from .serializers import ClimateDataSerializer
from .services import fetch_and_save_data

class FetchDataAPI(APIView):
    def post(self, request):
        fetch_and_save_data()
        return Response({"message": "Weather data saved successfully"})

class ClimateDataAPI(APIView):
    def get(self, request):
        data = ClimateData.objects.all()
        serializer = ClimateDataSerializer(data, many=True)
        return Response(serializer.data)
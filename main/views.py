import json
import time
from django.http import StreamingHttpResponse
from django.shortcuts import render
from .models import sensor_model
from .serializer import serial_convert
from datetime import timedelta
from django.utils import timezone
from .models import sensor_model
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

################################ GET METHOD ################################
def andon(request):
    return render(request, "andon.html")

def recieve_get(request):
        response = StreamingHttpResponse(streamer(), content_type="text/event-stream")
        return response

def streamer():
    while True:
        row = sensor_model.objects.latest('time')
        if row:
            data = serial_convert(row).data
            yield f"data: {json.dumps(data)}\n\n"
        else:
            yield 'data: {"message": "No data coming"}\n\n'
        time.sleep(.22)


################################ POST METHOD ################################
@api_view(['POST'])
def send_post(request):
    serializer=serial_convert(data=request.data)
    if serializer.is_valid():
         serializer.save()
         return Response(serializer.data,status=status.HTTP_201_CREATED)
    return Response(serializer.error,status=status.HTTP_400_BAD_REQUEST)


################################ (HISTORY) GET METHOD ################################
MINS = {"1m": 1, "10m": 10, "1h": 60, "1d": 1440, "7d": 10080}

@api_view(['GET'])
def history_data(request):
    since = timezone.now() - timedelta(minutes=MINS.get(request.GET.get("range"), 1))
    rows = list(sensor_model.objects.filter(time__gte=since).order_by("time").values("deg", "fah", "time"))
    return Response(rows[::max(1, len(rows) // 200)])

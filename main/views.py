import json
import time
from django.http import StreamingHttpResponse
from django.shortcuts import render
from .models import sensor_model
from .serializer import serial_convert


def andon(request):
    return render(request, "andon.html")

def get_data(request):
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
        time.sleep(0.2)

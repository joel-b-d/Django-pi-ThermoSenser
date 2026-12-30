import json
import time
from django.http import StreamingHttpResponse
from django.shortcuts import render
from .models import sensor_model
from .serializer import serial_convert

def get_data(request):
    if "text/event-stream" in request.headers.get("Accept", ""):
        response = StreamingHttpResponse(streamer(), content_type="text/event-stream")
        response["X-Accel-Buffering"] = "no"
        response["Cache-Control"] = "no-cache"
        return response
    return render(request, "andon.html")

def streamer():
    while True:
        row = sensor_model.objects.latest('time')
        if row:
            data = serial_convert(row).data
            #yield f"data: {json.dumps(data)}\n\n"
            yield f'data: {json.dumps(data)}\n\n' + ":" + " " * 2048 + "\n\n"   #only temp use prev line when html finished
        else:
            yield 'data: {"message": "No data yet"}\n\n'
        time.sleep(0.2)

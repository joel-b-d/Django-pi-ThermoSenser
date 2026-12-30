from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import sensor_model
from .serializer import serial_convert
from django.http import StreamingHttpResponse
import time,json

@api_view(['GET'])
def get_data(request):
    return StreamingHttpResponse(streamer(),content_type="text/event-stream")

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


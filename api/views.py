from django.shortcuts import get_object_or_404

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from datetime import datetime
from .serializer import StatusSerializer, ErrorSerializer
from .models import ErrorReport


# STATUS
@api_view(['GET'])
def get_server_status(request):
 return Response(StatusSerializer(
 {'status': 'running', 'date' : datetime.now()}).data)
 
# ERRORS

@api_view(['GET'])
def get_errors(request):
 errors = ErrorReport.objects.all()
 
 return Response(ErrorSerializer(errors, many=True).data)

@api_view(['GET'])
def get_error_from_code(request, code):
 e = get_object_or_404(ErrorReport, code=code)
 
 return Response(ErrorSerializer(e).data)


# PUBLIC ERROR REPORT 

@api_view(['POST'])
def create_error(request):
 serialized_error = ErrorSerializer(data=request.data)
 if serialized_error.is_valid():
     serialized_error.save()
     return Response(serialized_error.data, status=status.HTTP_201_CREATED)
 return Response(serialized_error.errors, status=status.HTTP_400_BAD_REQUEST)

# PUBLIC ERROR MODIFICATION

@api_view(['PUT', 'DELETE'])
def object_update(request, code):
    obj = get_object_or_404(ErrorReport, code=code)


    if request.method == 'PUT':
        serializer = ErrorSerializer(obj, data=request.data)


    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)


    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


    if request.method == 'DELETE':
        obj.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)



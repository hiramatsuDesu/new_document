from django.shortcuts import render

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import PgeDocument
from .serializers import PgeDocumentSerializer

from prometheus_client import Counter, Histogram


# Custom metrics
documents_created = Counter(
    'documents_created_total',
    'Total number of successfully created documents'
)

documents_exists = Counter(
    'documents_exists_total',
    'Total number of attempts to create duplicate documents'
)

documents_invalid = Counter(
    'documents_invalid_total',
    'Total number of invalid requests (invalid serializer)'
)

document_request_latency = Histogram(
    'document_request_latency_seconds',
    'Latency of the new_document view'
)


@api_view(['POST'])
def new_document(request):
    with document_request_latency.time():
        serializer = PgeDocumentSerializer(data=request.data)
        if serializer.is_valid():
            document_code = serializer.validated_data['pge_document_code']
            pge_document = PgeDocument.objects.filter(pge_document_code=document_code).first()
            if pge_document is None:
                serializer.save()
                documents_created.inc()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            else:
                documents_exists.inc()
                return Response(
                    {'Error': 'Object exists'},
                    status=status.HTTP_400_BAD_REQUEST
                )
        documents_invalid.inc()
        return Response(status=status.HTTP_400_BAD_REQUEST)

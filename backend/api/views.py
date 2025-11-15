from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status


@api_view(['POST'])
def create_professional(request):
    """
    POST /api/professionals - Test endpoint
    Returns a simple string response
    """
    return Response("Professional endpoint working!", status=status.HTTP_200_OK)

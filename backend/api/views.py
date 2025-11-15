from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.db import IntegrityError
from .models import Professional


@api_view(['POST'])
def create_professional(request):
    """
    POST /api/professionals
    Validates and stores professional data in the database
    
    Required fields:
    - full_name
    - email OR phone (at least one)
    - source (must be: direct, partner, or internal)
    """
    data = request.data
    
    # Validate full_name
    if not data.get('full_name'):
        return Response(
            {"error": "full_name is required"},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    # Validate email OR phone
    email = data.get('email') or None
    phone = data.get('phone') or None
    
    if not email and not phone:
        return Response(
            {"error": "Either email or phone is required"},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    # Validate source
    source = data.get('source')
    if not source:
        return Response(
            {"error": "source is required"},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    valid_sources = [choice[0] for choice in Professional.SOURCE_CHOICES]
    if source not in valid_sources:
        return Response(
            {"error": f"source must be one of: {', '.join(valid_sources)}"},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    # Create the professional
    try:
        professional = Professional.objects.create(
            full_name=data.get('full_name'),
            email=email,
            company_name=data.get('company_name'),
            job_title=data.get('job_title'),
            phone=phone,
            source=source
        )
        
        return Response({
            "id": professional.id,
            "full_name": professional.full_name,
            "email": professional.email,
            "company_name": professional.company_name,
            "job_title": professional.job_title,
            "phone": professional.phone,
            "source": professional.source,
            "created_at": professional.created_at.isoformat()
        }, status=status.HTTP_201_CREATED)
        
    except IntegrityError:
        if email and Professional.objects.filter(email=email).exists():
            return Response(
                {"error": "This email is already registered"},
                status=status.HTTP_400_BAD_REQUEST
            )
        elif phone and Professional.objects.filter(phone=phone).exists():
            return Response(
                {"error": "This phone number is already registered"},
                status=status.HTTP_400_BAD_REQUEST
            )
        else:
            return Response(
                {"error": "This professional already exists"},
                status=status.HTTP_400_BAD_REQUEST
            )
    
    except Exception as e:
        return Response(
            {"error": "An internal error occurred. Please try again later."},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )

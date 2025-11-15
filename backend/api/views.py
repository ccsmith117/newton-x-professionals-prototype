from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db import IntegrityError
from .models import Professional


class ProfessionalsView(APIView):
    
    def get(self, request):
        """
        GET /api/professionals
        """
        professionals = Professional.objects.all()
        
        data = [
            {
                "full_name": prof.full_name,
                "email": prof.email,
                "company_name": prof.company_name,
                "job_title": prof.job_title,
                "phone": prof.phone,
                "source": prof.source,
            }
            for prof in professionals
        ]
        
        return Response(data, status=status.HTTP_200_OK)
    
    def post(self, request):
        """
        POST /api/professionals
        """
        data = request.data
        
        if not data.get('full_name'):
            return Response(
                {"error": "full_name is required"},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        email = data.get('email') or None
        phone = data.get('phone') or None
        
        if not email and not phone:
            return Response(
                {"error": "Either email or phone is required"},
                status=status.HTTP_400_BAD_REQUEST
            )
        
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

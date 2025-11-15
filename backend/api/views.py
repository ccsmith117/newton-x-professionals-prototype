from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db import IntegrityError, transaction
from .models import Professional


class ProfessionalsBulkView(APIView):
    
    def post(self, request):
        """
        POST /api/professionals/bulk  
        """
        if not isinstance(request.data, list):
            return Response(
                {"error": "Request body must be an array of professional objects"},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        results = {
            "total": len(request.data),
            "successful": 0,
            "failed": 0,
            "results": []
        }
        
        for index, profile_data in enumerate(request.data):
            try:
                result = self._upsert_professional(profile_data, index)
                results["results"].append(result)
                
                if result["status"] == "success":
                    results["successful"] += 1
                else:
                    results["failed"] += 1
                    
            except Exception as e:
                results["failed"] += 1
                results["results"].append({
                    "index": index,
                    "status_code": 500,
                    "status": "error",
                    "error": "An unexpected error occurred",
                    "input": profile_data
                })
        
        # Determine appropriate HTTP status code
        if results["failed"] == 0:
            status_code = status.HTTP_201_CREATED  # All succeeded
        elif results["successful"] == 0:
            status_code = status.HTTP_400_BAD_REQUEST  # All failed
        else:
            status_code = status.HTTP_207_MULTI_STATUS  # Partial success
        
        return Response(results, status=status_code)
    
    def _upsert_professional(self, data, index):
 
        if not data.get('full_name'):
            return {
                "index": index,
                "status_code": 400,
                "status": "failed",
                "error": "full_name is required",
                "input": data
            }
        
        email = data.get('email') or None
        phone = data.get('phone') or None
        
        if not email and not phone:
            return {
                "index": index,
                "status_code": 400,
                "status": "failed",
                "error": "Either email or phone is required",
                "input": data
            }
        
        source = data.get('source')
        if not source:
            return {
                "index": index,
                "status_code": 400,
                "status": "failed",
                "error": "source is required",
                "input": data
            }
        
        valid_sources = [choice[0] for choice in Professional.SOURCE_CHOICES]
        if source not in valid_sources:
            return {
                "index": index,
                "status_code": 400,
                "status": "failed",
                "error": f"source must be one of: {', '.join(valid_sources)}",
                "input": data
            }
        
        lookup_field = 'email' if email else 'phone'
        lookup_value = email if email else phone
        
        try:
            professional = Professional.objects.filter(**{lookup_field: lookup_value}).first()
            
            if professional:
                professional.full_name = data.get('full_name')
                
                if 'email' in data:
                    professional.email = email
                if 'phone' in data:
                    professional.phone = phone
                if 'company_name' in data:
                    professional.company_name = data.get('company_name')
                if 'job_title' in data:
                    professional.job_title = data.get('job_title')
                if 'source' in data:
                    professional.source = source
                    
                professional.save()
                
                return {
                    "index": index,
                    "status_code": 200,
                    "status": "success",
                    "action": "updated",
                    "data": {
                        "id": professional.id,
                        "full_name": professional.full_name,
                        "email": professional.email,
                        "phone": professional.phone,
                        "company_name": professional.company_name,
                        "job_title": professional.job_title,
                        "source": professional.source,
                        "created_at": professional.created_at.isoformat()
                    }
                }
            else:
                professional = Professional.objects.create(
                    full_name=data.get('full_name'),
                    email=email,
                    company_name=data.get('company_name'),
                    job_title=data.get('job_title'),
                    phone=phone,
                    source=source
                )
                
                return {
                    "index": index,
                    "status_code": 201,
                    "status": "success",
                    "action": "created",
                    "data": {
                        "id": professional.id,
                        "full_name": professional.full_name,
                        "email": professional.email,
                        "phone": professional.phone,
                        "company_name": professional.company_name,
                        "job_title": professional.job_title,
                        "source": professional.source,
                        "created_at": professional.created_at.isoformat()
                    }
                }
                
        except IntegrityError:
            conflict_field = "phone" if lookup_field == "email" else "email"
            return {
                "index": index,
                "status_code": 400,
                "status": "failed",
                "error": f"This {conflict_field} is already registered with a different {lookup_field}",
                "input": data
            }
        except Exception as e:
            return {
                "index": index,
                "status_code": 500,
                "status": "error",
                "error": "An unexpected error occurred during upsert",
                "input": data
            }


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

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework import serializers
from ..services.file_services import *
import openpyxl



class ExcelUpload(APIView):
    class InputSerializer(serializers.Serializer):
        file= serializers.FileField(required = True)
    def post(self, request):
        serializers = self.InputSerializer(data=request.data)
        serializers.is_valid(raise_exception=True)
    
        print('views',request.data)
        # 1. File check
        if not request.data:
            return Response({"error": "File-ah upload pannunga (Key name: 'file')"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            # 2. Service-ah call panrom
            created_count =lead_upload_excel(**serializers.validated_data)
            print('created file', created_count)
            
            if created_count:
                return Response({"message": created_count }, status=status.HTTP_201_CREATED)
            else:
                return Response({"message": "Excel-la data edhum illa!"}, status=status.HTTP_400_BAD_REQUEST)
            
  

        except Exception as e:
            print("Error:", str(e))
            return Response({"error": f"Error occurred: {str(e)}"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)










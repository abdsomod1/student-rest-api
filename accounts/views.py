
from rest_framework.views import APIView, Response
from django.http import HttpRequest
from rest_framework import permissions, status
from accounts.models import CustomUser
from accounts.serializer import ProfileSerializer, RegisterSerializer
# Create your views here.
class RegisterView(APIView):
    permission_classes = [permissions.AllowAny,]
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ProfileView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self,request: HttpRequest, pk):
        try:
            user = CustomUser.objects.get(id=pk)
        except CustomUser.DoesNotExist:
            return Response(
                {'message': 'Invalid User'},
                status=status.HTTP_400_BAD_REQUEST
            )
        if request.user != user:
            return Response(
                {'message':'cannot view other user detail'},
                status=status.HTTP_403_FORBIDDEN
            )
        ser = ProfileSerializer(instance=user)
        return Response(ser.data, status=status.HTTP_200_OK)
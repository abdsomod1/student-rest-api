from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from accounts.views import RegisterView, ProfileView

urlpatterns =[
    path('register', RegisterView.as_view(), name='Register'),
    path('login', TokenObtainPairView.as_view(), name='login'),
    path('token/refresh', TokenRefreshView.as_view()),
    path('Profile/<int:pk>', ProfileView.as_view(), name='profile')
]
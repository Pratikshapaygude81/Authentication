from .views import RegisterView,LoginView,VerifyOTPView,ProfileUploadView,LogoutView
from django.urls import path
urlpatterns = [
    path('login/', LoginView.as_view(), name='login'),
    path('verify-otp/', VerifyOTPView.as_view(), name='verify-otp'),
    path('profile/upload/', ProfileUploadView.as_view(),name='profile-upload'),
    path('logout/',LogoutView.as_view(),name='logout'),
]
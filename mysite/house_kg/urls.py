from rest_framework import routers
from .views import *
from django.urls import path,include
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView, TokenVerifyView

routers = routers.DefaultRouter()

routers.register(r'users',UserProfileViewSet,basename='users_list')
routers.register(r'properties',PropertyViewSet,basename='property_list')
routers.register(r'images',ImagesViewSet,basename='images_list')
routers.register(r'review',ReviewViewSet,basename='review_list')


urlpatterns = [
    path('', include(routers.urls)),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/token/verify/', TokenVerifyView.as_view(), name='token_verify'),
]
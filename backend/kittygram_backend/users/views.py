from djoser.views import UserViewSet as DjoserUserViewSet
from rest_framework.authentication import TokenAuthentication


class CustomUserViewSet(DjoserUserViewSet):
    authentication_classes = (TokenAuthentication)

#define URL route for index() view
from django.urls import path
from . import views
from django.urls import include
from rest_framework import routers
from restaurant.views import MenuItemView, SingleMenuItemView

router = routers.DefaultRouter()
router.register(r'menus', views.MenuItemView)

urlpatterns = [
    path('', views.index, name='index'),
    path('menu/', MenuItemView.as_view(), name='menu-list-create'),
    path('menu/<int:pk>/', SingleMenuItemView.as_view(), name='menu-detail'),
    path('api-auth/', include('rest_framework.urls', namespace='rest_framework')),
]
# http://127.0.0.1:8000/restaurant/menu/
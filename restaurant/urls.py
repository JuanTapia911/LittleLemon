#define URL route for index() view
from django.urls import path
from . import views
from django.urls import include
from rest_framework import routers
from rest_framework.authtoken.views import obtain_auth_token
from restaurant.views import MenuItemsView, SingleMenuItemView, BookingViewSet

router = routers.DefaultRouter()
# router.register(r'menus', views.MenuItemView)
router.register(r'tables', BookingViewSet)

urlpatterns = [
    path('', views.index, name='index'),
    path('menu/', MenuItemsView.as_view(), name='menu-list-create'),
    path('menu/<int:pk>/', SingleMenuItemView.as_view(), name='menu-detail'),
    path('api-auth/', include('rest_framework.urls', namespace='rest_framework')),
    path('booking/', include(router.urls)),
    path('message/', views.msg),
    path('api-token-auth/', obtain_auth_token),
]
# http://127.0.0.1:8000/restaurant/menu/
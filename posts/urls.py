from django.urls import path
from .views import *

urlpatterns = [
    path('',post_list_api_view,name='show_list'),
    path('cereate/',post_create_api_view,name='create'),
    path('update/',post_update_api_view,name='update'),
    path('delete/',post_delete_api_view,name='delete'),
]
from django.urls import path
from . import views
urlpatterns = [
    path("register_user/",views.user_register,name='adduser'),
    path("user_login/",views.user_login,name="login_user"),
    path("userdetails/",views.user_journals,name="user-data"),
    path("updatedetails/<str:user_email>/",views.update_journals,name="update-user"),
    path("userdelete/<str:name>/",views.user_delete,name="delete-user")
]

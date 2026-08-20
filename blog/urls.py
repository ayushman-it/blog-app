from django.urls import path
from . import views

urlpatterns = [
    path('', views.landing),
    path('myadmin/', views.home, name="myadmin"),
    path('signup/', views.signup, name="signup"),
    path('login/', views.user_login, name="login"),
    path('delete/<int:id>/', views.delete_blog),
    path('edit/<int:id>/', views.edit_blog),
    path('view/<int:id>/', views.blog_details),
]


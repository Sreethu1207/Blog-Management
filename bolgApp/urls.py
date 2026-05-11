from django.urls import path

from bolgApp import views

urlpatterns = [
    path('', views.index, name='index'),
    path('registration', views.userRegistration, name='registration'),
    path('login_view', views.login_view, name='login_view'),
    path('user_dashboard', views.userDashboard, name='user_dashboard'),
    path('logout_view', views.logout_view, name='logout_view'),
    path('create_blog', views.create_blog, name='create_blog'),
    path('view_blog', views.view_blog, name='view_blog'),
    path('user_blogs', views.user_blogs, name='user_blogs'),
    path('detailed_blog/<int:id>/', views.detailed_blog, name='detailed_blog'),
    path('update_blog/<int:id>/', views.update_blog, name='update_blog'),
    path('delete_blog/<int:id>/', views.delete_blog, name='delete_blog'),
]

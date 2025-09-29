from django.urls import path
from . import views
urlpatterns = [
    path("", views.home, name = "home"), 
    path("views/", views.views, name = "views"), 
    path('login/', views.login_user, name = 'login'),
     path('logout/', views.logout_user, name = 'logout'),
  
    path("viewall/", views.view_student, name = "view_student"), 
    path('save_student/', views.save_student, name = 'save_student'),
    path('delete/', views.delete_student, name = 'delete'),
    path('update/', views.update_student, name = 'update'),



]

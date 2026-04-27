from django.urls import path
from django.contrib.auth import views as auth_views # Importa esto
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'), 
    path('facebook/login/', views.facebook_login, name='facebook_login'),
    path('facebook/callback/', views.facebook_callback, name='facebook_callback'),
    path('facebook/dashboard/', views.dashboard, name='dashboard'),
    path('facebook/publicar/', views.publicar_facebook, name='publicar_facebook'),
    path('facebook/post/<str:post_id>/metricas/', views.actualizar_metricas_post, name='actualizar_metricas'),
    
    # NUEVA RUTA DE SALIDA
    path('logout/', auth_views.LogoutView.as_view(next_page='inicio'), name='logout'),
]
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('portfolio/', views.portfolio, name='portfolio'),
    path('departments/', views.departments, name='departments'),
    path('blog/', views.blog, name='blog'),
    path('doctors/', views.doctors, name='doctors'),
    path('pages/', views.pages, name='pages'),
    path('register/', views.register, name='register'),
    path('contact/', views.contact, name='contact'),
    path("appointment/", views.appointment, name="appointment"),
    path('set/', views.set_session),   # 👈 ADD THIS
    path('get/', views.get_session),   # 👈 MUST ADD THIS
    path('dashboard/', views.dashboard),
    path('delete_session/', views.delete_session, name='delete_session'),
    path('product/<int:id>/', views.product_detail),
    
    
]


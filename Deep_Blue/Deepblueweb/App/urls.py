from django.urls import path
from . import views

urlpatterns = [
    path('',views.index, name='index'),
    path('login/',views.login,name='login'),
    path('register/',views.register,name='register'),
    path('about/',views.about,name='about'),
    path('contact/',views.contact,name='contact'),
    path('logout/',views.logout,name='logout'),
    path('audio/',views.receive_audio,name='recieve_audio'),
    path('recorder/',views.recorder,name='recorder'),
    path('note/<int:num>/',views.note,name='note'),
    path('delete_note/<int:pk>',views.delete_note,name='delete-note'),
    path('search/',views.search,name='search')
]

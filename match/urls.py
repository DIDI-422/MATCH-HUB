from django.urls import path
from . import views

app_name='match'

urlpatterns=[
    path('',views.home,name='home'),
    # path('ad-login/',views.ad_login,name='ad_login'),
    path('all-players/',views.all_players,name='all_players'),
    path('insert/success',views.insert,name='success'),
    path('insert/',views.insert_form,name='insert_form'),
    path('search/',views.search, name='search'),
    path('detail/<str:confirmation_code>/',views.detail, name="detail"),
    path('delete/<str:confirmation_code>/',views.delete, name="delete"),
    path('edit/<str:confirmation_code>/',views.edit_form, name="edit"),
    path('update/<str:confirmation_code>/',views.update, name="update"),
]
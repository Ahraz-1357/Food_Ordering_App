# in this file we add the paths to the to diffrent webpages 


from django.urls import path
from . import views

urlpatterns=[
    path('',views.MenuList.as_view(),name='home'),
    path('item/<int:pk>/',views.MenuItemDetail.as_view(),name='menu_item')
    
]
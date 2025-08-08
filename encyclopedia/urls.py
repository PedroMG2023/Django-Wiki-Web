from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path('<str:tittlePage>', views.EntryPage, name="EntryPage"),
    path("search/", views.QueryPage, name="search"),
    path("new/", views.NewPage, name="new"),
    #path('<str:name>', views.greet, name="greet"),
]

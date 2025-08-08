from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path('<str:tittlePage>', views.EntryPage, name="EntryPage"),
    #path('<str:name>', views.greet, name="greet"),
]

from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path('<str:title>', views.EntryPage, name="EntryPage"),
    path('wiki/<str:link>', views.wikiLink, name="wikiLink"),
    path("search/", views.QueryPage, name="search"),
    path("new/", views.NewPage, name="new"),
    path("edit/<str:title>", views.EditPage, name="edit"),
    path("random/", views.RandomPage, name="random"),
    #path('<str:name>', views.greet, name="greet"),
]

from django.shortcuts import render
from django.http import HttpResponse

from . import util


def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })

def EntryPage(request, namePage):
    return HttpResponse(f"Esta deberia de ser una pagina para { namePage }")
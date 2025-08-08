from django.shortcuts import render
from django.http import HttpResponse

# Biblioteca para pasar archivos de textos a markdown
from markdown2 import Markdown

from . import util


def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })

def EntryPage(request, titlePage):

    content = util.get_entry(titlePage)

    if content is None:
        return render(request, "encyclopedia/error.html", {
            "message": "Página no encontrada"
            })
    
    markdowner = Markdown()

    content = markdowner.convert(content)

    return render(request, "encyclopedia/entry.html", {
         "tittle": titlePage,
         "content": content
     })


    return HttpResponse(f"Esta deberia de ser una pagina para { titlePage }")
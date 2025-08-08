from django.shortcuts import render
from django.http import HttpResponse

# Biblioteca para pasar archivos de textos a markdown
from markdown2 import Markdown

from . import util


def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })

def EntryPage(request, tittlePage):

    content = util.get_entry(tittlePage)

    if content is None:
        return render(request, "encyclopedia/error.html", {
            "message": "Página no encontrada"
            })
    
    content = markdownToHtml(tittlePage)

    return render(request, "encyclopedia/entry.html", {
         "tittle": tittlePage,
         "content": content
     })

# En esta funcion, debe de retornar un listado de busqueda con palabras similares a la consulta si no se encuentra
# En caso contrario solo lo redirigimos

def QueryPage(request):

    query = request.GET.get("q")

    content = util.get_entry(query)

    if content is None:

        entriesList = util.list_entries()
        entriesFound = []

        for string in entriesList:

            if query.lower() in string.lower():
                entriesFound.append(string)

        return render(request, "encyclopedia/query.html", {
            "entries": entriesFound
            })
    
    content = markdownToHtml(query)

    return render(request, "encyclopedia/entry.html", {
        "tittle": query,
        "content": content
    })

def markdownToHtml(tittle):

    content = util.get_entry(tittle)

    markdowner = Markdown()

    content = markdowner.convert(content)

    return content

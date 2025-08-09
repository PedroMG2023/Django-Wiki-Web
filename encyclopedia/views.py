from django.shortcuts import render, redirect
from django.http import HttpResponse
import random

# Biblioteca para pasar archivos de textos a markdown
from markdown2 import Markdown

from . import util


def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })

def EntryPage(request, title):
    content = util.get_entry(title)
    if content is None:
        return render(request, "encyclopedia/error.html", {
            "message": "Página no encontrada"
        })
    content = markdownToHtml(title)
    return render(request, "encyclopedia/entry.html", {
        "title": title,
        "content": content
    })

def wikiLink(request, link):
    content = util.get_entry(link)
    if content is None:
        return render(request, "encyclopedia/error.html", {
            "message": "Página no encontrada"
        })
    content = markdownToHtml(link)
    return render(request, "encyclopedia/entry.html", {
        "title": link,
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
        "title": query,
        "content": content
    })

def NewPage(request):
    if request.method == "POST":
        title = request.POST.get("title")
        content = request.POST.get("content")
        if util.get_entry(title):
            # Si ya existe una entrada con ese título entonces mandamos
            return render(request, "encyclopedia/new.html", {
                "error": "¡Ya existe una entrada con ese título!",
                "title": title,
                "content": content
            })
        util.save_entry(title, content)
        return redirect('EntryPage', title=title)
    return render(request, "encyclopedia/new.html")

def EditPage(request, title):
    if request.method == "POST":
        content = request.POST.get("content")
        util.save_entry(title, content)
        return redirect('EntryPage', title=title)
    # GET: mostrar formulario con contenido actual
    content = util.get_entry(title)
    if content is None:
        return render(request, "encyclopedia/error.html", {
            "message": "La página no existe"
        })
    return render(request, "encyclopedia/edit.html", {
        "title": title,
        "content": content
    })

def RandomPage(request):
    entries = util.list_entries()
    if not entries:
        return render(request, "encyclopedia/error.html", {
            "message": "No hay entradas disponibles."
        })
    random_entry = random.choice(entries)
    return redirect('EntryPage', title=random_entry)
    



def markdownToHtml(title):
    content = util.get_entry(title)
    markdowner = Markdown()
    content = markdowner.convert(content)
    return content

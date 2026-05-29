import random as rnd
from django.shortcuts import render, redirect
import markdown2
from . import util
from django import forms

class CreatingPageForm(forms.Form):
    page_name = forms.CharField(label="Page's name", max_length=100)
    page_markdown = forms.CharField(
        label="Markdown content",
        widget=forms.Textarea(attrs={
            "rows": 8,
            "cols": 60,
            "placeholder": "Write your Markdown here..."
        })
    )

class EditingPageForm(forms.Form):
    page_markdown = forms.CharField(
        label="Markdown content",
        widget=forms.Textarea(attrs={
            "rows": 8,
            "cols": 60,
            "placeholder": "Write your Markdown here..."
        })
    )

def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })



def wiki(request, name):
    entries = util.list_entries()

    for entry in entries:
        if entry.lower() == name.lower():
            return render(request, "encyclopedia/pages.html", {
                "name": entry,
                "body": markdown2.markdown(util.get_entry(entry))
            })

    return render(request, "encyclopedia/pages.html", {
        "name": "404",
        "body": "<h1>Error</h1><p>This page was not added yet, feel free to add it.</p>"
    })

def edit(request, name):
    if(request.method == 'POST'):
        form = EditingPageForm(request.POST)

        if form.is_valid():
            form_cleaned = form.cleaned_data
            title = name
            content = form_cleaned["page_markdown"].replace("\r\n", "\n")
            util.save_entry(title, content)
            return redirect("wiki", name=title)
    else:
        form = EditingPageForm(initial={
            "page_markdown": util.get_entry(name)
        })

    return render(request, "encyclopedia/edit_page.html", {
        'form': form,
        'name': name
    })

def search(request):
    query = str(request.GET.get("q")).lower()

    if query == "none" or query == "":
        return render(request, "encyclopedia/search.html", {
            "entries": []
        })

    newList = []

    for item in util.list_entries():
        if str(item).lower() == query:
            return redirect("wiki", name=item)
        elif query in str(item).lower():
            newList.append(item)

    return render(request, "encyclopedia/search.html", {
        "entries": newList
    })

def create(request):
    if request.method == "POST":
        form = CreatingPageForm(request.POST)

        if form.is_valid():
            form_cleaned = form.cleaned_data
            title = form_cleaned["page_name"]
            content = form_cleaned["page_markdown"].replace("\r\n", "\n")

            if title.lower() in [entry.lower() for entry in util.list_entries()]:
                return render(request, "encyclopedia/create_page.html", {
                    "form": form,
                    "error": "This page already exists."
                })

            util.save_entry(title, content)
            return redirect("wiki", name=title)

    else:
        form = CreatingPageForm()

    return render(request, "encyclopedia/create_page.html", {
        "form": form
    })

def random(request):
    page = rnd.choice(util.list_entries())
    return redirect("wiki", name=page)

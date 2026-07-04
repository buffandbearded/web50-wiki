import random

import markdown2
from django.http import HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse

from . import util

# this file holds all the view functions for the encyclopedia app,
# things like showing an entry, searching, creating pages, editing pages,
# and jumping to a random page


def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })


def entry(request, title):
    # try to grab the raw markdown for this entry
    content = util.get_entry(title)

    # if get_entry returns None, that means no file matched the title,
    # so we show a simple error page instead of crashing
    if content is None:
        return render(request, "encyclopedia/error.html", {
            "title": title
        })

    # markdown2 turns the .md content into actual HTML tags,
    # which we mark as safe in the template so Django renders it as HTML
    # instead of escaping it into plain text
    html_content = markdown2.markdown(content)

    return render(request, "encyclopedia/entry.html", {
        "title": title,
        "content": html_content
    })


def search(request):
    # the sidebar search box submits a GET request with a "q" parameter
    query = request.GET.get("q", "").strip()

    entries = util.list_entries()

    # loop through entries case-insensitively so "Python" and "python"
    # both count as the same match
    for entry_title in entries:
        if query.lower() == entry_title.lower():
            # exact match, so send the user straight to that entry
            return HttpResponseRedirect(reverse("entry", args=[entry_title]))

    # no exact match, so build a list of any entries that contain
    # the search term anywhere in their title
    matches = [e for e in entries if query.lower() in e.lower()]

    return render(request, "encyclopedia/search.html", {
        "query": query,
        "matches": matches
    })


def new_page(request):
    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        content = request.POST.get("content", "").strip()

        # stop duplicate titles from overwriting an existing entry by accident
        if util.get_entry(title) is not None:
            return render(request, "encyclopedia/create.html", {
                "error": f"An entry called '{title}' already exists."
            })

        util.save_entry(title, content)
        return HttpResponseRedirect(reverse("entry", args=[title]))

    # GET request just shows the empty form
    return render(request, "encyclopedia/create.html")


def edit(request, title):
    if request.method == "POST":
        content = request.POST.get("content", "")
        # save_entry overwrites the file if it already exists,
        # which is exactly what we want for an edit
        util.save_entry(title, content)
        return HttpResponseRedirect(reverse("entry", args=[title]))

    # GET request loads the existing markdown so the user can edit it
    content = util.get_entry(title)
    return render(request, "encyclopedia/edit.html", {
        "title": title,
        "content": content
    })


def random_page(request):
    entries = util.list_entries()
    # random.choice picks one item out of the list at random
    title = random.choice(entries)
    return HttpResponseRedirect(reverse("entry", args=[title]))
"""Views for the planner app."""
from django.shortcuts import render, get_object_or_404
from .models import Vegetable, SEASONAL_OPTIONS


def vegetable_list(request):
    """Show all vegetables, filtered by choice of season."""
    vegetables = Vegetable.objects.all()
    season = request.GET.get("season")
    if season:
        vegetables = vegetables.filter(season=season)
    context = {
        "vegetables": vegetables,
        "seasons": SEASONAL_OPTIONS,
        "selected_season": season,
    }


    return render(request,"planner/vegetable_list.html", context)


def vegetable_detail(request, pk):
    """Show a vegetable, or a 404 page if that vegetable does not exist."""
    vegetable = get_object_or_404(Vegetable, pk=pk)
    return render(
        request, "planner/vegetable_detail.html", {"vegetable": vegetable})



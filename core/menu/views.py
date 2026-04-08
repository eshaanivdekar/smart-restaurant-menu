from django.shortcuts import render
from .models import Category, FoodItem
from django.http import JsonResponse

def menu_view(request):
    categories = Category.objects.all()
    return render(request, 'menu.html', {'categories': categories})


def chatbot(request):
    msg = request.GET.get('msg').lower()

    if "veg" in msg:
        items = FoodItem.objects.filter(is_veg=True)
        names = [i.name for i in items]
        return JsonResponse({"reply": f"Veg items: {', '.join(names)}"})

    elif "spicy" in msg:
        items = FoodItem.objects.filter(is_spicy=True)
        names = [i.name for i in items]
        return JsonResponse({"reply": f"Spicy items: {', '.join(names)}"})

    elif "hello" in msg:
        return JsonResponse({"reply": "Hello! Welcome 😊"})

    else:
        return JsonResponse({"reply": "Try asking for veg or spicy food 😄"})

def menu(request):
    categories = Category.objects.all()
    return render(request, 'menu.html', {'categories': categories})
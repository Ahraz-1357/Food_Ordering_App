from django.shortcuts import render 
from django.views import generic 
from .models import Item, MEAL_TYPE 
  
# Create your views here. 
class MenuList(generic.ListView): 
    queryset = Item.objects.filter(status=1).order_by("-date_created")  # Only show available items
    template_name = "index.html" 
 
    def get_context_data(self, **kwargs): 
        context = super().get_context_data(**kwargs) 
        context['meals'] = MEAL_TYPE 
        return context 
     
     
class MenuItemDetail(generic.DetailView): 
    model = Item 
    template_name = "menu_item_detail.html"





# ***********************************************************
# from django.shortcuts import render
# from .models import Item, MEAL_TYPE

# def MenuList(request):
#     item_list = Item.objects.all()  # <-- This gets *ALL* items (available + unavailable)
#     meals = MEAL_TYPE                # meal type choices from models

#     context = {
#         "item_list": item_list,
#         "meals": meals,
#     }
#     return render(request, "index.html", context)

# class MenuItemDetail(generic.DetailView): 
#     model = Item 
#     template_name = "menu_item_detail.html"
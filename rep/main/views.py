from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.urls import path
from .tab import Table
from .get_names import all_name

def index(request):
    context = {
        'all_name': all_name(),
        'current_name': Table('tp_AlcoDeclarationStates').ret()
    }
    return render(request, 'index.html', context)

@csrf_exempt
def update_name(request):
    if request.method == 'POST':
        link_name = request.POST.get('link_name')
        context = {
            'all_name': all_name(),
            'current_name': Table(link_name).ret()
        }
    return render(request, 'index.html', context)
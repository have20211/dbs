from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.db import connection
from .tab import Table
from .get_names import all_name
import traceback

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

@csrf_exempt
def execute_sql(request):
    if request.method == 'POST':
        query = request.POST.get('query', '')
        
        if not query:
            return JsonResponse({'error': 'Пустой запрос'}, status=400)
        
        try:
            with connection.cursor() as cursor:
                cursor.execute(query)
                
                if cursor.description is not None:
                    columns = [col[0] for col in cursor.description]
                    results = []
                    rows = cursor.fetchall()
                    
                    for row in rows:
                        converted_row = []
                        for value in row:
                            if value is None:
                                converted_row.append(None)
                            else:
                                try:
                                    converted_row.append(str(value))
                                except:
                                    converted_row.append(str(value))
                        results.append(converted_row)
                    
                    return JsonResponse({
                        'columns': columns,
                        'results': results,
                        'row_count': len(results)
                    })
                else:
                    return JsonResponse({
                        'message': f'Запрос выполнен успешно. Затронуто строк: {cursor.rowcount}'
                    })
                    
        except Exception as e:
            error_details = traceback.format_exc()
            return JsonResponse({
                'error': str(e),
                'details': error_details
            }, status=400)
    
    return JsonResponse({'error': 'Метод не поддерживается'}, status=405)
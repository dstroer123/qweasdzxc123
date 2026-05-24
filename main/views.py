from django.shortcuts import render, redirect
import datetime

def login_page(request):
    return render(request, 'login.html')


def home(request):
    # 1. Проверка "логина"
    if not request.GET.get('login'):
        return redirect('login')

    # 2. Логирование запроса в файл
    with open('requests_log.txt', 'a', encoding='utf-8') as f:
        f.write(f"Time: {datetime.datetime.now()}\n")
        f.write(f"Method: {request.method}\n")
        f.write(f"Path: {request.path}\n")
        f.write(f"GET: {request.GET.dict()}\n")
        f.write("-" * 40 + "\n")

    return render(request, 'home.html')
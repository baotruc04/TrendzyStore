from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.contrib.auth.forms import UserCreationForm  # Fallback
from .models import Product
from .forms import CreateUserForm  # Sửa khoảng trắng, import form tùy chỉnh
from django.views.decorators.csrf import csrf_exempt  # Tạm thời để test AJAX
from django.contrib.auth import authenticate, login
import csv
from django.contrib.auth.models import User
from django.http import HttpResponse
import openpyxl
from reportlab.pdfgen import canvas 


def register(request):
    form = CreateUserForm()
    if request.method == "POST":
        form = CreateUserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')  # Chuyển hướng sau khi đăng ký thành công
    context = {'form': form}
    return render(request, 'app/register.html', context)


def export_users_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="users.csv"'

    writer = csv.writer(response)
    writer.writerow(['ID', 'Username', 'Email'])

    for user in User.objects.all():
        writer.writerow([user.id, user.username, user.email])

    return response


def export_users_excel(request):
    workbook = openpyxl.Workbook()
    sheet = workbook.active
    sheet.append(['ID', 'Username', 'Email'])

    for user in User.objects.all():
        sheet.append([user.id, user.username, user.email])

    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = 'attachment; filename=users.xlsx'
    workbook.save(response)
    return response

# Xuất PDF
def export_users_pdf(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename=users.pdf'

    p = canvas.Canvas(response)
    p.setFont("Helvetica", 12)
    y = 800
    p.drawString(100, y, "Danh sách người dùng:")

    for user in User.objects.all():
        y -= 20
        p.drawString(100, y, f"{user.id} - {user.username} - {user.email}")

    p.showPage()
    p.save()
    return response





def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            context = {'error': 'Tên đăng nhập hoặc mật khẩu không đúng'}
            return render(request, 'app/login.html', context)
    context = {}
    return render(request, 'app/login.html', context)
def home(request):
    featured_products = Product.objects.filter(is_featured=True)[:4]
    context = {'featured_products': featured_products}
    return render(request, 'app/home.html', context)

def cart(request):
    context = {}
    return render(request, 'app/cart.html', context)

def checkout(request):
    context = {}
    return render(request, 'app/checkout.html', context)

@csrf_exempt  # Tạm thời để test, sau này tích hợp CSRF token
def updateItem(request):
    if request.method == "POST":
        product_id = request.POST.get('productId')
        action = request.POST.get('action')
        # Logic cập nhật giỏ hàng (tạm thời)
        return JsonResponse({'message': f'Updated item {product_id} with action {action}'})
    return JsonResponse({'error': 'Invalid request'}, status=400)
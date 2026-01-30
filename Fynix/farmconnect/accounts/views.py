from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required

from accounts.models import Profile
from market.models import Product, Order
from chatapp.models import Message
from market.models import Product

def payment(request):
    pid = request.GET.get('product')
    product = Product.objects.get(id=pid)
    return render(request, 'payment.html', {'product': product})


# 🔐 LOGIN
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect("select_role")

    return render(request, "login.html")


# 📝 REGISTER
def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        if not User.objects.filter(username=username).exists():
            user = User.objects.create_user(username=username, password=password)
            user.save()

            # profile create pannrom (role later select pannalaam)
            Profile.objects.create(user=user, role="farmer")

            login(request, user)
            return redirect("select_role")

    return render(request, "register.html")


# 🎭 ROLE SELECT
@login_required
def select_role(request):
    if request.method == "POST":
        role = request.POST.get("role")

        profile = Profile.objects.get(user=request.user)
        profile.role = role
        profile.save()

        if role == "farmer":
            return redirect("farmer_dashboard")
        else:
            return redirect("buyer_dashboard")

    return render(request, "role_select.html")


# 🚜 FARMER DASHBOARD
@login_required
def farmer_dashboard(request):
    if request.method == "POST":
        name = request.POST.get("name")
        price = request.POST.get("price")
        quantity = request.POST.get("quantity")
        image = request.FILES.get("image")

        Product.objects.create(
            farmer=request.user,
            name=name,
            price=price,
            quantity=quantity,
            image=image
        )

    products = Product.objects.filter(farmer=request.user)
    return render(request, "farmer_dashboard.html", {"products": products})


# 🛒 BUYER DASHBOARD
@login_required
def buyer_dashboard(request):
    products = Product.objects.all().order_by("-created_at")
    return render(request, "buyer_dashboard.html", {"products": products})


# 💬 CHAT PAGE
@login_required
def chat_view(request, user_id):
    receiver = User.objects.get(id=user_id)

    if request.method == "POST":
        text = request.POST.get("text")
        Message.objects.create(
            sender=request.user,
            receiver=receiver,
            text=text
        )

    messages = Message.objects.filter(
        sender__in=[request.user, receiver],
        receiver__in=[request.user, receiver]
    ).order_by("timestamp")

    return render(request, "chat.html", {
        "messages": messages,
        "receiver": receiver
    })


# 🚪 LOGOUT
def logout_view(request):
    logout(request)
    return redirect("login")
@login_required
def chat_view(request, user_id):
    other_user = User.objects.get(id=user_id)

    messages = Message.objects.filter(
        sender__in=[request.user, other_user],
        receiver__in=[request.user, other_user]
    ).order_by("timestamp")

    if request.method == "POST":
        Message.objects.create(
            sender=request.user,
            receiver=other_user,
            text=request.POST.get("message")
        )
        return redirect("chat", user_id=other_user.id)

    return render(request, "chat.html", {
        "messages": messages,
        "other_user": other_user
    })
@login_required
def chat_view(request, user_id):
    other_user = User.objects.get(id=user_id)

    if request.method == "POST":
        Message.objects.create(
            sender=request.user,
            receiver=other_user,
            text=request.POST.get("message")
        )

    chats = Message.objects.filter(
        sender__in=[request.user, other_user],
        receiver__in=[request.user, other_user]
    ).order_by("timestamp")

    return render(request, "chat.html", {
        "chats": chats,
        "other_user": other_user
    })
from django.shortcuts import render, get_object_or_404
from market.models import Product

def payment(request):
    product_id = request.GET.get('product')
    product = get_object_or_404(Product, id=product_id)

    return render(request, 'payment.html', {
        'product': product
    })

@login_required
def order_history(request):
    orders = Order.objects.filter(buyer=request.user)
    return render(request, "orders.html", {"orders": orders})
@login_required
def buyer_products(request):
    products = Product.objects.all()
    return render(request, 'buyer_products.html', {'products': products})


@login_required
def chat_view(request):
    return render(request, 'chat.html')


@login_required
def order_history(request):
    return render(request, 'orders.html')


@login_required
def payment_view(request):
    return render(request, 'payment.html')
def chat_view(request):
    return render(request, 'chat.html')
from django.contrib.auth.models import User
from django.shortcuts import render, redirect

def register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        if User.objects.filter(username=username).exists():
            return render(request, "register.html", {"error": "Username already exists"})

        User.objects.create_user(username=username, password=password)
        return redirect("login")

    return render(request, "register.html")
def admin_login(request):
    return render(request, 'admin_login.html')
def admin_logout(request):
    return redirect('admin_login')
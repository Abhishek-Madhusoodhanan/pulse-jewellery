from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from .models import Product

# Home page
def home(request):
    return render(request, 'index.html')

# Combined login & signup view
def login_view(request):
    signup_form = UserCreationForm()
    login_error = None

    if request.method == 'POST':
        # Login form submission
        if 'login_submit' in request.POST:
            username = request.POST.get('username')
            password = request.POST.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f"Welcome back, {username}!")
                return redirect('home')
            else:
                login_error = "Invalid username or password."

        # Signup form submission
        elif 'signup_submit' in request.POST:
            signup_form = UserCreationForm(request.POST)
            if signup_form.is_valid():
                signup_form.save()
                messages.success(request, "Account created successfully! Please login.")
                return redirect('login')
            else:
                messages.error(request, "Please correct the errors below.")

    context = {
        'signup_form': signup_form,
        'login_error': login_error,
    }
    return render(request, 'login.html', context)

# Shop Gold page
def shopGold(request):
    return render(request, "shopGold.html")

# Gold Chain page
def goldchain(request):
    return render(request, "goldchain.html")

# Search view
def search_view(request):
    query = request.GET.get('q', '').strip().lower()
    if "gold" in query:
        return redirect("shopGold")
    results = Product.objects.filter(name__icontains=query) | Product.objects.filter(category__icontains=query)
    if results.exists():
        return render(request, "search_results.html", {"query": query, "results": results})
    else:
        return render(request, "noornaments.html", {"query": query})
def category_view(request):
    return render(request, 'category.html')

def noornaments_view(request):
    type_param = request.GET.get('type', None)  # optional filter
    context = {'type': type_param}
    return render(request, 'noornaments.html', context)
def contact(request):
    return render (request,"contact.html")


def cart(request):
    return render (request,"cart.html")
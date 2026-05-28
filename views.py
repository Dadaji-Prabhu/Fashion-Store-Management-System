from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
from .models import Category

def home(request):
    categories = Category.objects.all()
    return render(request, 'catalogdemo/home.html', {
        'categories': categories
    })

def subcategory(request):
    return HttpResponse("SUBCATEGORY PAGE")

def products(request):
    return HttpResponse("PRODUCT PAGE")

from django.http import HttpResponse
from .models import Category

# Chatgpt1
# def category_view(request, name):
#     category = Category.objects.get(name__iexact=name)
#     return HttpResponse(f"Category found: {category.name}")

def category_context(request):
    from .models import Category
    return {'categories': Category.objects.all()}

def category_detail(request, cat_id):
    category = Category.objects.get(id=cat_id)
    return render(request, 'catalogdemo/category.html', {
        'category': category
    })

from .models import Category, SubCategory

def subcategory_list(request, cat_id):
    category = Category.objects.get(id=cat_id)
    subcategories = SubCategory.objects.filter(category=category)

    return render(
        request,
        'catalogdemo/subcategories.html',
        {
            'category': category,
            'subcategories': subcategories
        }
    )
from .models import Product, SubCategory

def product_list(request, sub_id):
    subcategory = SubCategory.objects.get(id=sub_id)
    products = Product.objects.filter(subcategory=subcategory)

    return render(
        request,
        'catalogdemo/products.html',
        {
            'subcategory': subcategory,
            'products': products
        }
    )

from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()

    return render(request, 'catalogdemo/register.html', {'form': form})

def cart_detail(request):
    cart = request.session.get('cart', {})

    total_price = 0
    for item in cart.values():
        item['total'] = item['price'] * item['quantity']
        total_price += item['total']

    return render(
        request,
        'catalogdemo/cart.html',
        {
            'cart': cart,
            'total_price': total_price
        }
    )
def cart_increase(request, product_id):
    cart = request.session.get('cart', {})
    pid = str(product_id)

    if pid in cart:
        cart[pid]['quantity'] += 1

    request.session['cart'] = cart
    return redirect('cart_detail')


def cart_decrease(request, product_id):
    cart = request.session.get('cart', {})
    pid = str(product_id)

    if pid in cart:
        cart[pid]['quantity'] -= 1
        if cart[pid]['quantity'] <= 0:
            del cart[pid]

    request.session['cart'] = cart
    return redirect('cart_detail')


def cart_add(request, product_id):
    product = Product.objects.get(id=product_id)

    cart = request.session.get('cart', {})

    if str(product_id) in cart:
        cart[str(product_id)]['quantity'] += 1
    else:
        cart[str(product_id)] = {
            'name': product.name,
            'price': float(product.price),
            'quantity': 1,
        }

    request.session['cart'] = cart
    return redirect('cart_detail')


def cart_remove(request, product_id):
    cart = request.session.get('cart', {})

    if str(product_id) in cart:
        del cart[str(product_id)]

    request.session['cart'] = cart
    return redirect('cart_detail')

# Checkout
from .forms import CheckoutForm
from .models import Order
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

@login_required
def checkout(request):
    cart = request.session.get('cart', {})

    if not cart:
        return redirect('cart_detail')

    total_price = 0
    for item in cart.values():
        total_price += item['price'] * item['quantity']

    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            order = Order.objects.create(
                full_name=form.cleaned_data['full_name'],
                address=form.cleaned_data['address'],
                phone=form.cleaned_data['phone'],
                payment_method=form.cleaned_data['payment_method'],
                total_amount=total_price
            )

            request.session['cart'] = {}
            return redirect('order_success', order_id=order.id)

    else:
        # GET request → prefill user name
        initial_data = {
            'full_name': request.user.get_full_name() or request.user.username
        }
        form = CheckoutForm(initial=initial_data)

    return render(request, 'catalogdemo/checkout.html', {
        'form': form,
        'total_price': total_price
    })

def order_success(request, order_id):
    order = Order.objects.get(id=order_id)
    return render(request, 'catalogdemo/order_success.html', {'order': order})

from django.contrib.auth.decorators import login_required
@login_required
def checkout(request):
    cart = request.session.get('cart', {})

    if not cart:
        return redirect('cart_detail')

    total_price = 0
    for item in cart.values():
        total_price += item['price'] * item['quantity']

    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            order = Order.objects.create(
                full_name=form.cleaned_data['full_name'],
                address=form.cleaned_data['address'],
                phone=form.cleaned_data['phone'],
                payment_method=form.cleaned_data['payment_method'],
                total_amount=total_price
            )

            request.session['cart'] = {}
            return redirect('order_success', order_id=order.id)
    else:
        form = CheckoutForm()

    return render(request, 'catalogdemo/checkout.html', {
        'form': form,
        'total_price': total_price
    })

from django.contrib.auth.decorators import login_required
@login_required
def checkout(request):
    cart = request.session.get('cart', {})

    if not cart:
        return redirect('cart_detail')

    total_price = 0
    for item in cart.values():
        total_price += item['price'] * item['quantity']

    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            order = Order.objects.create(
                full_name=form.cleaned_data['full_name'],
                address=form.cleaned_data['address'],
                phone=form.cleaned_data['phone'],
                payment_method=form.cleaned_data['payment_method'],
                total_amount=total_price
            )

            request.session['cart'] = {}
            return redirect('order_success', order_id=order.id)

    else:
        form = CheckoutForm()

    return render(request, 'catalogdemo/checkout.html', {
        'form': form,
        'total_price': total_price
    })



from django.db.models import Avg
from .models import Product, SubCategory

def product_list(request, sub_id):
    subcategory = SubCategory.objects.get(id=sub_id)

    products = Product.objects.filter(subcategory=subcategory).annotate(
        avg_rating=Avg('ratings__rating')
    )

    return render(
        request,
        'catalogdemo/products.html',
        {
            'subcategory': subcategory,
            'products': products
        }
    )
from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Avg
from .models import Product, ProductRating
from .forms import ProductRatingForm
def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    avg_rating = product.ratings.aggregate(avg=Avg('rating'))['avg']
    reviews = ProductRating.objects.filter(product=product).order_by('-created_at')

    form = None
    if request.user.is_authenticated:
        # show form only for logged-in users
        form = ProductRatingForm()

    return render(request, 'catalogdemo/product_detail.html', {
        'product': product,
        'avg_rating': avg_rating,
        'reviews': reviews,
        'form': form
    })


@login_required
def add_rating(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    # if already rated update it
    existing = ProductRating.objects.filter(product=product, user=request.user).first()

    if request.method == "POST":
        form = ProductRatingForm(request.POST, instance=existing)
        if form.is_valid():
            rating_obj = form.save(commit=False)
            rating_obj.product = product
            rating_obj.user = request.user
            rating_obj.save()

    return redirect('product_detail', product_id=product.id)

from django.shortcuts import render, redirect
from .form import UserRegisterForm   # corrected import
from .models import SiteSetting
from django.http import HttpResponse
from .models import CategorySection
from .models import Category

# Function to get site title by key
def get_site_title(key, default):
    setting = SiteSetting.objects.filter(key=key).first()
    return setting.value if setting else default

# Generic page renderer
def render_page(request, template: str, title_key: str, default_title: str):
    title = get_site_title(title_key, default_title)
    logo_obj = SiteSetting.objects.filter(key='homelogo').first()
    logo = logo_obj.value if logo_obj else None

    context = {
        'title': title,
        'logo': logo,
    }
    return render(request, template, context)
# --------------------------
# Standard Pages
# --------------------------
def home(request):
    sections = CategorySection.objects.all()
    categories = Category.objects.all()
    data={
        'sections': sections,
        'categories': categories
    }
    return render(request, 'myapp/index.html', data)

def about(request):
    return render(request, 'myapp/about.html', 'about_title', 'About',)  # ← sahi

def contact(request):
    return render_page(request, 'myapp/contact.html', 'contact_title', 'Contact')  # ← sahi

def portfolio(request):
    return render_page(request, 'myapp/portfolio.html', 'portfolio_title', 'Portfolio')  # ← sahi

def departments(request):
    return render_page(request, 'myapp/departments.html', 'departments_title', 'departments')  # ← sahi

def blog(request):
    return render_page(request, 'myapp/blog.html', 'blog_title', 'Blog')  # ← sahi

def doctors(request):
    username = request.session.get('username')
    if not username:
        return redirect('home')  # ya redirect('/')##sessions set data
    context = {
        'username': username,
        'doctors_title': 'Doctors',
    }
    return render(request, 'myapp/doctors.html', context)  # ← sahi

def pages(request):
    return render_page(request, 'myapp/pages.html', 'pages_title', 'Pages')  # ← sahi


# --------------------------
# User Registration
# --------------------------

def register(request):
    form = UserRegisterForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        user = form.save(commit=False)
        user.set_password(form.cleaned_data['password'])
        user.save()
        return redirect('home')

    return render(request, 'myapp/register.html', {'form': form})

from django.shortcuts import render, redirect

from django.shortcuts import render, redirect, get_object_or_404
from .models import Blog
from .form import BlogForm

# List all blogs
def blog_list(request):
    blogs = Blog.objects.all().order_by('-date')
    return render(request, 'blog_list.html', {'blogs': blogs})

# Add or edit a blog
def blog_edit(request, blog_id=None):
    if blog_id:
        blog = get_object_or_404(Blog, id=blog_id)
    else:
        blog = None

    if request.method == 'POST':
        form = BlogForm(request.POST, request.FILES, instance=blog)
        if form.is_valid():
            form.save()
            return redirect('blog_list')
    else:
        form = BlogForm(instance=blog)

    return render(request, 'blog_edit.html', {'form': form})






from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

def appointment(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        date = request.POST.get("date")
        disease = request.POST.get("disease")
        message = request.POST.get("message")

        # yaha database save bhi kar sakte ho

        return JsonResponse({
            "message": "Appointment booked successfully!"
        })
    
####dynamic routing ####
def product_detail(request, id):
   category = get_object_or_404(Category, id=id)
   return render(request, 'myapp/product_detail.html', {'category': category})



###session set  ###

def set_session(request):
   ##request.session['username'] = 'sonam'
   ##  print(request.session.items())   # 👈 check here
   ## return HttpResponse("Session set")
  if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        request.session['username'] =username
        request.session['pass'] =password
  return render(request, 'myapp/login.html')

###SESSION get  ###
def get_session(request):
    usernames = request.session.get('username')
    upass = request.session.get('pass')
    userinfo = {
        'user': usernames,
        'userpass': upass,
    }

    return HttpResponse(str(userinfo))
    
#####dashboard#####

def dashboard(request):
    username = request.session.get('username')

    if username:
        return HttpResponse("Welcome to Dashboard, {username}")
    else:
        return HttpResponse("Please login first")
    

####sessio deleete ya logout ###
def delete_session(request):
    del request.session['username']
    return HttpResponse("Session delete ho gaya")    

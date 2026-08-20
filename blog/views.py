from django.shortcuts import render, redirect
from .models import Blog, Profile
from django.contrib.auth.models import User 
from django.contrib.auth import authenticate, login


def landing(request):

    # fetch
    getBlog = Blog.objects.all()
    # getBlog = Blog.objects.get(id=35) = {1}
    # [{}]
    # getBlog = Blog.objects.filter(title="Python Coding")

    search = request.GET.get("search")

    if search:
        getBlog = Blog.objects.filter(
            title__icontains = search
        )
    else:
        getBlog = Blog.objects.all()


    # Fetch Index.html template
    return render(request, "home.html", {
        "blogs": getBlog
    })
    

def home(request):
    # Form Method {POST | GET | PUT | DELETE}
    if request.method == "POST":
        # Column = Modal -------form input (Value)
        title = request.POST.get("title")

        # Column = Modal -------form input (Value)
        description = request.POST.get('description')

        # Blog Objects = DataBase
        Blog.objects.create(
            title = title,
            description = description
        )


    # fetch
    getBlog = Blog.objects.all()


    # Fetch Index.html template
    return render(request, "index.html", {
        "blogs": getBlog
    })


def delete_blog(reqeust, id):
    # Fetching current id
    blog = Blog.objects.get(id=id)

    blog.delete()

    return redirect("/")


# Edit 
def edit_blog(request, id):
    # Fetching current id
    blog = Blog.objects.get(id=id)

    if request.method == "POST":

        blog.title = request.POST.get("title")
        blog.description = request.POST.get("description")

        blog.save()

        return redirect('/')
    
    # Fetch Index.html template
    return render(request, "edit.html", {
        "blogs": blog
    })


# View Page
def blog_details(request, id):
    blog = Blog.objects.get(id=id)

    return render(request, "blog_details.html", {
        "blog": blog
    })


# Auth
def signup(request):

    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        Profile.objects.create(
            user=user
        )

        return redirect("login")

    return render(request, "signup.html")

# User Login

def user_login(request):

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username = username,
            password = password
        )

        if user is not None:
            login(request, user)

            return redirect("myadmin")
        else:
            return render(request, "login.html", {
                "error":"Invlaid username or password"
            })

    return render(request, "login.html")


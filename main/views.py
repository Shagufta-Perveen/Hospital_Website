from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth import get_user_model

# Create your views here.
def home(request):
    return render(request, 'main/index.html')

def about(request):
    return render(request, 'main/about.html')

def services(request):
    return render(request, 'main/services.html')

def contact(request):
    if request.method == 'POST':
        # Handle form submission
        name = request.POST.get('name', '')
        email = request.POST.get('email', '')
        phone = request.POST.get('phone', '')
        subject = request.POST.get('subject', '')
        message = request.POST.get('message', '')
        
        # In a real application, you would save this to a database or send an email
        # For now, we'll just print it to the console
        print(f"Contact Form Submission:\nName: {name}\nEmail: {email}\nPhone: {phone}\nSubject: {subject}\nMessage: {message}")
        
        # Redirect or re-render with success message
        context = {'success': True}
        return render(request, 'main/contact.html', context)
    
    return render(request, 'main/contact.html')


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request, user)
            return redirect('main:index')
        else:
            return render(request, 'main/login.html', {'error': 'Invalid username or password'})
    return render(request, 'main/login.html')


def signup_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        User = get_user_model()
        # Basic validation
        if not username or not password or not email:
            return render(request, 'main/signup.html', {'error': 'All fields are required'})
        try:
            user = User.objects.create_user(username=username, email=email, password=password)
            user.save()
            # Log the user in after signup
            auth_user = authenticate(request, username=username, password=password)
            if auth_user is not None:
                auth_login(request, auth_user)
            return redirect('main:index')
        except Exception as e:
            return render(request, 'main/signup.html', {'error': str(e)})
    return render(request, 'main/signup.html')




def logout_view(request):
    auth_logout(request)
    return redirect('main:index')

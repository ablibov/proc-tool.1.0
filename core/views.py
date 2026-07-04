from django.shortcuts import render

def index(request):
    return render(request, 'index.html')

def blog_info(request):
    return render(request, 'blog-info.html')

def buyer_forpass(request):
    return render(request, 'buyer-forpass.html')

def buyer_login(request):
    return render(request, 'buyer-login.html')

def buyer_profile(request):
    return render(request, 'buyer-profile.html')

def buyer_reg(request):
    return render(request, 'buyer-reg.html')

def buyer_request(request):
    return render(request, 'buyer-request.html')

def create_project(request):
    return render(request, 'create-project.html')

def create_request(request):
    return render(request, 'create-request.html')

def final_buyer(request):
    return render(request, 'final-buyer.html')

def final_seller(request):
    return render(request, 'final-seller.html')

def seller_forpass(request):
    return render(request, 'seller-forpass.html')

def seller_login(request):
    return render(request, 'seller-login.html')

def seller_profile(request):
    return render(request, 'seller-profile.html')

def seller_reg(request):
    return render(request, 'seller-reg.html')

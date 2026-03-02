from django.shortcuts import render
# Create your views here.

def cookie_count(request):
    print("Cookies from client:", request.COOKIES)
    count=int(request.COOKIES.get('count',0))
    count=count-1
    response = render(request, 'testapp/count.html', {'count': count})
    response.set_cookie('count', count)
    return response
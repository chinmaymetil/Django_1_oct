from django.shortcuts import render, HttpResponse

# Create your views here.

def home(request):
    #return HttpResponse("Welcome Django")
    return render(request,"home.html")

def addition(request,methods=(['GET','POST'])):
    if request.method=="POST":
        n1=request.POST['num1']
        n2=request.POST['num2']

        result=int(n1)+int(n2)

        return HttpResponse("Addition=%d"%result)




def about(request):
    #return HttpResponse("This is About Page")
    return render(request,"about.html")

def gallery(request):
    return render(request,"gallery.html")
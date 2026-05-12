from django.shortcuts import render,redirect
from .models import Contacts
from .forms import ContactForm

# Create your views here.
def Home(request):
    return render(request,'index.html')

def About(request):
    return render(request,'about.html')
    
def Posts(request):
    return render(request,'posts.html')
    
def Contact(request):
    # a = Contacts.object.all()
    form = ContactForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('contact')
    return render(request,'contacts.html',{'form':form})


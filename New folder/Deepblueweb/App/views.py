import email
from unicodedata import name
from django.shortcuts import render
from django.contrib.auth import authenticate 
from django.contrib import auth
from django.shortcuts import redirect
from django.contrib.auth.models import User
from django.http.response import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from .models import MeetingModel
from .speechtotxt import  speechconvert, get_large_audio_transcription
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm

# Create your views here.

def index(request):
    if request.user.is_authenticated:
        values = MeetingModel.objects.filter(user=request.user.id)
        if request.method == 'POST':
            return render(request,'App/index.html')
        return render(request,'App/index.html',{
            "Notes":values
        })
    else:
        return redirect('login')

def login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username,password=password)
        if user is not None:
            auth.login(request,user)
            print(user)
            print("user found ")
            return redirect('index')
        else:
            messages.error(request, "Username or Password is incorrect")
            return redirect('login')
    return render(request,'App/login.html',{'Login':True})

def logout(request):
    auth.logout(request)
    return redirect('login')

def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST.get('password')
        try:
            user = User.objects.create_user(username,email,password)
            user.save()
            # print("user created ")
            messages.success(request, 'Account was created for ' + username)
        except:
            return render(request,'App/login.html',{'errors':"There seems to be some issues . Try a different username and email"})
    return render(request,'App/login.html')

def about(request):
    return render(request,'App/about.html')

def contact(request):
    if request.method == "POST":
        name = request.POST['name']
        email = request.POST['email']
        subject = request.POST['subject']
        message = request.POST['message']
        if len(name)<2 or len(email)<3 or len(subject)<2 or len(message)<4:
            messages.error(request, "Please fill the form correctly")
        else:
            messages.success(request, "Your message has been sent successfully")
        
    return render(request, 'App/contact.html')

# curl  -F "audio=@output.wav;type=audio/wav" -F "username=kt"  http://localhost:8080/audio/
@csrf_exempt
def receive_audio(request):
    if request.method == 'POST':
        try:
            audio = request.FILES['audio']
            username = request.POST['username']
            text = speechconvert(audio)
            print(text)
            return HttpResponse("Files Received")
        except Exception as e:
            return HttpResponse("Exception occured cannot process files")
           
def search(request):
    query = request.GET.get('query',False)
    Notes = MeetingModel.objects.filter(title__icontains=query)
    params = {'Notes': Notes}
    return render(request, 'App/search.html', params)

def recorder(request):
    if request.user.is_authenticated:
        if request.method == 'POST':
            try:
                audio = request.FILES['audio']
                title = request.POST['title']
                text = get_large_audio_transcription(audio)
                print(text)
                Note = MeetingModel(notes=text,title=title,user=User.objects.get(pk=request.user.id))
                Note.save()
                return redirect('index')
            except Exception as e:
                print(e)
                Note = MeetingModel(notes="Unable to understand Audio",title=request.POST['title'],user=User.objects.get(pk=request.user.id))
                Note.save()
                return redirect('index')
        return render(request,'App/recorder.html')
    else:
        print("NOT AUTHENTICATED")
        return redirect('login')

def note(request,num):
    if request.user.is_authenticated:
        note = MeetingModel.objects.get(pk=num)
        return render(request,'App/notes.html',{
            "Note":note
        })
    else:
        return redirect('login')

def delete_note(request,pk=None):
    if request.user.is_authenticated:
        MeetingModel.objects.get(id=pk).delete()
        return redirect('/')



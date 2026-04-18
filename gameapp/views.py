from django.shortcuts import render,redirect
from .models import CreateAccount,Contact,Feedback

from django.contrib import messages

from django.http import JsonResponse
import random

# Create your views here.

def home(request):
    return render(request, 'gameapp/html/login.html')

def showCreate(request):
    return render(request, 'gameapp/html/create.html')

def createAccount(request):
    if request.method=='GET':
        return render(request, 'gameapp/html/create.html')
    if request.method=='POST':
        userId=request.POST["userId"]
        password=request.POST["password"]
        name=request.POST["name"]
        gender=request.POST["gender"]
        address=request.POST["address"]
        
        ca=CreateAccount(userId=userId,password=password,name=name,gender=gender,address=address)
        ca.save()
        
        messages.success(request, "Account created Successfully")
        return render(request,'gameapp/html/create.html')

def login(request):
    if request.method=='GET':
        return render(request,'gameapp/html/login.html')
    if request.method=='POST':
        userId=request.POST["userId"]
        password=request.POST["password"]
        
        user_obj=CreateAccount.objects.filter(userId=userId,password=password)
        x=len(user_obj)
        if x>0:
            request.session["user_session"]=userId
            u_dict={
                "u_data":user_obj
            }
            return render(request, 'gameapp/html/userHome.html',u_dict)
        
        else:
            messages.error(request, 'Invalid Credential.')
            return render(request,'gameapp/html/login.html')
        
def contactus(request):
    if request.method=='GET':
        return render(request, 'gameapp/html/contactus.html')   
    if request.method=='POST':
        name=request.POST["name"] 
        email=request.POST["email"]
        phone=request.POST["phone"]
        gender=request.POST["gender"]
        question=request.POST["question"]
        
        c=Contact(name=name,email=email,phone=phone,gender=gender,question=question)
        c.save()
        
        messages.success(request, "Contact Added Successfully.")
        return render(request,"gameapp/html/contactus.html")
    

def view_contact(request):
    contact_obj=Contact.objects.all()
    contact_dict={
       "contact_data":contact_obj,
    }
    return render(request,'gameapp/html/view_contact.html',contact_dict)

    
def aboutus(request):
    return render(request, "gameapp/html/aboutus.html")

def faq(request):
    return render(request,'gameapp/html/faq.html')

def rockPaperScissor(request):
    return render(request,"gameapp/html/rockPaperScissor.html")


        
        

def play(request):

    user_choice = request.GET.get('choice')
    options = ['rock', 'paper', 'scissors']
    computer_choice = random.choice(options)

    # get session values
    round_num = request.session.get('round', 0)
    user_score = request.session.get('user_score', 0)
    computer_score = request.session.get('computer_score', 0)

    # increase round
    round_num += 1

    # round result
    if user_choice == computer_choice:
        result = "Draw"

    elif (
        (user_choice == 'rock' and computer_choice == 'scissors') or
        (user_choice == 'paper' and computer_choice == 'rock') or
        (user_choice == 'scissors' and computer_choice == 'paper')
    ):
        result = "You Win!"
        user_score += 1

    else:
        result = "Computer Wins!"
        computer_score += 1

    final_result = ""

    # if 5 rounds completed
    if round_num == 5:

        if user_score > computer_score:
            final_result = "🏆 You are the overall winner!"
        elif computer_score > user_score:
            final_result = "💻 Computer is the overall winner!"
        else:
            final_result = "🤝 Match Draw!"

        # reset for next game
        request.session['round'] = 0
        request.session['user_score'] = 0
        request.session['computer_score'] = 0

    else:
        # store progress
        request.session['round'] = round_num
        request.session['user_score'] = user_score
        request.session['computer_score'] = computer_score

    return JsonResponse({
        'round': round_num,
        'user': user_choice,
        'computer': computer_choice,
        'result': result,
        'user_score': user_score,
        'computer_score': computer_score,
        'final_result': final_result
    })
    
def userHome(request):
    return render(request,'gameapp/html/userHome.html')

def logOut(request):
    if "user_session" not in request.session.keys():
        return redirect("login")

    del request.session["user_session"]  ### it is used to destroy the session
    return redirect("login")

def editprofile(request):
    if "user_session" not in request.session.keys():
        return redirect("login")
    
    if request.method=="GET":
        loggedIn_userId=request.session["user_session"] # fetching value from session
        user_Object=CreateAccount.objects.get(userId=loggedIn_userId) # finding the objects
        
        user_dict={
            "user_data":user_Object
        }
        return render(request,'gameapp/html/edit_profile.html',user_dict)
    
    if request.method=="POST":
        password=request.POST["password"]
        loggedIn_userId=request.session["user_session"]
        user_Object=CreateAccount.objects.get(userId=loggedIn_userId) # finding the objects
        
        user_Object.password=password
        user_Object.save()
        user_dict={
            "user_data":user_Object
        }
        
        messages.success(request,"Password Changed Successfully")
        return render(request, 'gameapp/html/edit_profile.html',user_dict)

def feedback(request):
    if request.method=="GET":
        loggedIn_userId=request.session["user_session"] # fetching value from session
        user_Object=CreateAccount.objects.get(userId=loggedIn_userId) # finding the objects
        
        user_dict={
            "user_data":user_Object
        }
        return render(request,'gameapp/html/feedback.html',user_dict)
    
    if request.method=="POST":
        userId=request.POST["userId"]
        name=request.POST["name"]
        gamename=request.POST["gamename"]
        rating=request.POST["rating"]
        
        f=Feedback(userId=userId,name=name,gamename=gamename,rating=rating)
        f.save()
        
        messages.success(request, "Feedback Added Successfully.")
        return render(request,"gameapp/html/feedback.html")
    
def view_feedback(request):
    feedback_obj=Feedback.objects.all()
    feedback_dict={
       "feedback_data":feedback_obj,
    }
    return render(request,'gameapp/html/view_feedback.html',feedback_dict)
    
def numberGuessing(request):
    if 'number' not in request.session:
        request.session['number'] = random.randint(1, 100)
        request.session['attempts'] = 0
    return render(request,'gameapp/html/numberGuessingGame.html')

def guess_number(request):
    if request.method == "POST":
        user_guess = int(request.POST.get('guess'))

        number = request.session.get('number')
        attempts = request.session.get('attempts', 0)

        attempts += 1
        request.session['attempts'] = attempts
        

        if user_guess < number:
            message = "Too Low!"
         
        elif user_guess > number:
            message = "Too High!"
            print(number)
        else:
            message = f"🎉 Correct! You guessed in {attempts} attempts."

            # reset game
            request.session['number'] = random.randint(1, 100)
            request.session['attempts'] = 0

        return JsonResponse({
            'message': message,
            'attempts': attempts
            
        })
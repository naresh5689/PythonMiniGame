from django.urls import path
from .import views

urlpatterns = [
    
    path("",views.home, name="home"),
    path('showCreate/', views.showCreate, name='showCreate'),
    path('createAccount/', views.createAccount, name='createAccount'),
    path('login/', views.login, name='login'),
    path('contactus/',views.contactus, name="contactus"),
    path('view_contact/',views.view_contact, name="view_contact"),
    path('aboutus/',views.aboutus, name="aboutus"),
    path("faq/",views.faq,name="faq"),
    path('rockPaperScissor/',views.rockPaperScissor,name="rockPaperScissor"),
    path('feedback/',views.feedback, name="feedback"),
    path("view_feedback/",views.view_feedback, name="view_feedback"),
    
    path('play/',views.play, name="play"),
    
    path('userHome/',views.userHome,name="userHome"),
    path('logOut/',views.logOut, name="logOut"),
    
    path('editprofile/',views.editprofile, name="editprofile"),
    
    path('numberGuessing/',views.numberGuessing, name="numberGuessing"),
    path('guess/', views.guess_number, name='guess'),
   
    
]

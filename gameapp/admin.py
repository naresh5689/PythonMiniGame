from django.contrib import admin
from gameapp.models import CreateAccount,Contact,Feedback


class Admin_Contact(admin.ModelAdmin):
    list_display=('name','email','phone','gender','question','date')  ### it will show data in tabular format.
    search_fields=('name',)
    
class Admin_CreateAccount(admin.ModelAdmin):
    list_display=('userId','password','name','gender','address','date')
    search_fields=('name',)
    
class Admin_Feedback(admin.ModelAdmin):
    list_display=('userId','name','gamename','rating','date')
    search_fields=('name',)

# Register your models here.
admin.site.register(CreateAccount,Admin_CreateAccount)
admin.site.register(Contact,Admin_Contact)
admin.site.register(Feedback,Admin_Feedback)

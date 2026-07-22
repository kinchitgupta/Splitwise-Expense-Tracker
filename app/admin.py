from django.contrib import admin
from django.contrib.auth.models import User

from .models import *

admin.site.register(Admin)
admin.site.register(Login)
admin.site.register(UserData)
admin.site.register(CreateGroup)
admin.site.register(Members)
admin.site.register(Expense)
admin.site.register(ExpenseSplit)
admin.site.register(Transition)
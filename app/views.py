from urllib.parse import urlencode

from django.contrib.auth.models import User
from django.http import HttpResponseRedirect
from django.shortcuts import render, redirect
from django.contrib.auth.hashers import make_password, check_password
from django.utils.text import format_lazy

from .models import *

def index(request):
    return render(request,'index.html')

def admin_reg(request):
    if request.session.has_key('usertype'):
        user = request.session['usertype']
        if user == 'admin':
            if request.method == "POST":
                name = request.POST['T1']
                email = request.POST['T2']
                password = request.POST['T3']
                ut="admin"

                obj=Admin()
                obj.name=name
                obj.email=email

                obj1=Login()
                obj1.email=email
                obj1.password=make_password(password)
                obj1.usertype=ut

                obj.save()
                obj1.save()

                return render(request,'admin_reg.html',{'msg':"success"})
            else:
                return render(request,'admin_reg.html')
        else:
            return HttpResponseRedirect('../autherror/')
    else:
        return HttpResponseRedirect('../autherror/')

def show_admin(request):
    if request.session.has_key('usertype'):
        user = request.session['usertype']
        if user == 'admin':
            data = Admin.objects.all()
            return render(request,'show_admin.html',{'data':data})
        else:
            return HttpResponseRedirect('../autherror/')
    else:
        return HttpResponseRedirect('../autherror/')


def user_reg(request):
    if request.method == "POST":
        nickname = request.POST['T1']
        address = request.POST['T2']
        contact = request.POST['T3']
        upi = request.POST.get('T4')
        bio = request.POST['T5']
        email = request.POST['T6']
        password = request.POST['T7']
        ut = "user"

        obj = UserData()
        obj.nickname = nickname
        obj.address = address
        obj.contact = contact
        obj.upi_id = upi
        obj.bio = bio
        obj.email = email

        obj1 = Login()
        obj1.email = email
        obj1.password = make_password(password)
        obj1.usertype = ut

        obj1.save()
        obj.save()
        return render(request, 'user_reg.html',{'msg':"success"})
    else:
        return render(request, 'user_reg.html')

def edit_user(request):
    if request.session.has_key('usertype'):
        user = request.session['usertype']
        email = request.session['email']
        if user == 'user':
            if request.method == "POST":
                nickname = request.POST['T1']
                City = request.POST['T2']
                contact = request.POST['T3']
                upi = request.POST['T4']
                bio = request.POST['T5']

                spark = UserData.objects.get(email=email)
                spark.nickname = nickname
                spark.address = City
                spark.contact = contact
                spark.upi_id = upi
                spark.bio = bio
                spark.save()
                return HttpResponseRedirect('../user_dashboard')
            else:
                data = UserData.objects.get(email=email)
                return render(request,'edit_user.html',{'data':data})
        else:
            return HttpResponseRedirect('../autherror/')
    else:
        return HttpResponseRedirect('../autherror/')

def create_group(request):
    if request.session.has_key('usertype'):
        user = request.session['usertype']
        if user == 'user':
            user_id = request.POST['H1']
            data = UserData.objects.get(user_id=user_id)
            return render(request,'create_group.html',{'data':data})
        else:
            return HttpResponseRedirect('../autherror/')
    else:
        return HttpResponseRedirect('../autherror/')

def create_group1(request):
    if request.session.has_key('usertype'):
        user = request.session['usertype']
        if user == 'user':
            if request.method == "POST":
                u = request.POST['H2']
                na = request.POST['T1']
                passkey = request.POST['T2']

                data = UserData.objects.get(user_id=u)
                if CreateGroup.objects.filter(passkey=passkey).exists():
                    return render(request,'create_group.html',{'msg':"key is already taken",'data':data})

                obj=CreateGroup()
                obj.user_id=u
                obj.group_name=na
                obj.passkey=passkey
                obj.save()
                return HttpResponseRedirect('../user_dashboard')

            else:
                return render(request, 'create_group.html')
        else:
            return HttpResponseRedirect('../autherror/')
    else:
        return HttpResponseRedirect('../autherror/')

def update_group(request):
    if request.session.has_key('usertype'):
        user = request.session['usertype']
        if user == 'user':
            if request.method == "POST":
                gid = request.POST['H1']
                data = CreateGroup.objects.get(group_id=gid)
                return render(request,'update_group.html',{'gid':data})
            else:
                return render(request,'update_group.html')
        else:
            return HttpResponseRedirect('../autherror/')
    else:
        return HttpResponseRedirect('../autherror/')

def update_group1(request):
    if request.session.has_key('usertype'):
        user = request.session['usertype']
        if user == 'user':
            if request.method == "POST":
                i = request.POST['Q1']
                n = request.POST['T1']
                p = request.POST['T2']
                get = CreateGroup.objects.get(group_id=i)
                get.group_name = n
                get.passkey = p
                get.save()
                return HttpResponseRedirect('../user_dashboard/')
            else:
                return render(request, 'update_group.html',{'msg':"Error Occur"})
        else:
            return HttpResponseRedirect('../autherror/')
    else:
        return HttpResponseRedirect('../autherror/')

def del_group(request):
    if request.session.has_key('usertype'):
        user = request.session['usertype']
        if user == 'user':
            if request.method == "POST":
                Q1 = request.POST['H2']
                data = CreateGroup.objects.get(group_id=Q1)
                data.delete()
                return HttpResponseRedirect('../user_dashboard/')
            else:
                return HttpResponseRedirect('../user_dashboar/')
        else:
            return HttpResponseRedirect('../autherror/')
    else:
        return HttpResponseRedirect('../autherror/')

def join_group(request):
    if request.session.has_key('usertype'):
        user = request.session['usertype']
        if user == 'user':
            if request.method == "POST":
                passcode = request.POST['T2']
                group = CreateGroup.objects.filter(
                        passkey=passcode).first()
                if not group:
                    return render(request,'join_group.html',{'msg':"Invalid Entry"})

                return HttpResponseRedirect(f'../group_dashboard/{group.group_id}/')

            else:
                return render(request,'join_group.html')
        else:
            return HttpResponseRedirect('../autherror/')
    else:
        return HttpResponseRedirect('../autherror/')

def leave_group(request):
    if request.session.has_key('usertype'):
        user = request.session['usertype']
        email = request.session['email']
        if user == 'user':
            if request.method == "POST":
                gid = request.POST['H1']
                user = UserData.objects.get(email=email)
                group = CreateGroup.objects.get(group_id=gid)
                data = Members.objects.get(user = user , group = group)
                data.delete()
                return HttpResponseRedirect('../user_dashboard/')
            return None
        else:
            return HttpResponseRedirect('../autherror/')
    else:
        return HttpResponseRedirect('../autherror/')

def group_dashboard(request,group_id):
    if request.session.has_key('usertype'):
        email = request.session['email']
        user = request.session['usertype']
        if user == 'user':
            group = CreateGroup.objects.filter(group_id=group_id).first()
            if not group:
                return render(request, "join_group.html", {'msg': "Invalid Passcode"})

            user = UserData.objects.get(email=email)
            call = Members.objects.filter(group=group,user=user).exists()
            if not call:
                Members.objects.create(user=user, group=group)
            members = Members.objects.filter(group=group)
            expense = Expense.objects.filter(group=group).prefetch_related('expensesplit_set__user')

            leader = (group.user_id == user.user_id)

            return render(request,'group_dashboard.html',{'group':group,'member':members,'expense':expense,'leader':leader})
        else:
            return HttpResponseRedirect('../autherror/')
    else:
        return HttpResponseRedirect('../autherror/')

def approved(request):
    if request.session.has_key('usertype'):
        user = request.session['usertype']
        if user == 'user':
            if request.method == "POST":
                gid = request.POST['A1']
                sid = request.POST['A2']

                obj = ExpenseSplit.objects.get(split_id=sid)
                obj.approved = not obj.approved
                obj.save()

                return HttpResponseRedirect(f'../../group_dashboard/{gid}')
            return None
        else:
            return HttpResponseRedirect('../autherror/')
    else:
        return HttpResponseRedirect('../autherror/')

def add_expense(request):
    if request.session.has_key('usertype'):
        user = request.session['usertype']
        email = request.session['email']
        if user == 'user':
            if request.method == "POST":
                group_id = request.POST['S1']
                group = CreateGroup.objects.get(group_id=group_id)

                user_email = UserData.objects.get(email=email)

                call = Members.objects.filter(group=group,user=user_email).exists()
                if not call:
                    return render(request,'add_expense.html',{'msg':"Somthing Wrong!"})
                members = Members.objects.filter(group=group)
                return render(request,'add_expense.html',{'group':group,'member':members})
            else:
                group_id = request.GET.get('group_id')
                msg = request.GET.get('msg')
                if group_id:
                    group = CreateGroup.objects.get(group_id=group_id)
                    members = Members.objects.filter(group=group)
                    return render(request,'add_expense.html',{'group':group,'member':members,'msg':msg})
                return render(request,'add_expense.html')

        else:
            return HttpResponseRedirect('../autherror/')
    else:
        return HttpResponseRedirect('../autherror/')

def add_expense1(request):
    if request.session.has_key('usertype'):
        user = request.session['usertype']
        if user == 'user':
            if request.method == "POST":
                gid = request.POST['H1']
                category = request.POST['T1']
                location = request.POST['T2']
                amount = float(request.POST['T3'])
                split = request.POST['split']

                group = CreateGroup.objects.get(group_id=gid)

                user_email = UserData.objects.get(email= request.session['email'])
                members = Members.objects.filter(group=group)

                call = Expense.objects.create(
                    group=group,
                    user=user_email,
                    category=category,
                    location=location,
                    amount=amount,
                    splitwise_type=split,
                )

                if split == "equal":
                    include_me = request.POST.get('include_me')

                    if include_me:
                        split_member = members
                    else:
                        split_member = members.exclude(user=user_email)

                    count = split_member.count()
                    if count == 0:
                        call.delete()
                        msg = urlencode({'group_id':gid,'msg':'No Expenses Add On Single User'})
                        return redirect(f"../add_expense/?{msg}")

                    divide = amount / count

                    for m in split_member:
                        ExpenseSplit.objects.create(
                            expense = call,
                            user = m.user,
                            amount = divide
                        )
                elif split == "custom":
                    total = 0

                    for m in members:
                        amt = request.POST.get(f'amount_{m.user.user_id}')
                        if amt:
                            amt = float(amt)
                            total += amt
                            ExpenseSplit.objects.create(
                                expense = call,
                                user = m.user,
                                amount = amt
                            )
                    if round(total, 2) > round(amount, 2):
                        call.delete()
                        msg = urlencode({'group_id':gid,'msg':'Split Total Amount Is Not Match With Amount'})
                        return redirect(f"../add_expense/?{msg}")
                text = urlencode({'group_id':gid,'msg':'Success'})
                return redirect(f"../add_expense/?{text}")
            else:
                return render(request,'add_expense.html')
        else:
            return HttpResponseRedirect('../autherror/')
    else:
        return HttpResponseRedirect('../autherror/')

def edit_expense(request):
    if request.session.has_key('usertype'):
        user = request.session['usertype']
        email = request.session['email']
        if user == 'user':
            if request.method == "POST":
                gid = request.POST['A1']
                sid = request.POST['A2']
                eid = request.POST['A3']
                group = CreateGroup.objects.get(group_id=gid)
                user = UserData.objects.get(email=email)
                split = ExpenseSplit.objects.get(split_id=sid)
                expense = Expense.objects.get(expense_id=eid)
                return render(request,'edit_expense.html',{'expense':expense,'split':split,'group':group,'user':user})
            return None
        else:
            return HttpResponseRedirect('../autherror/')
    else:
        return HttpResponseRedirect('../autherror/')

def edit_expense1(request):
    if request.session.has_key('usertype'):
        user = request.session['usertype']
        if user == 'user':
            if request.method == "POST":
                eid = request.POST['A1']
                sid = request.POST['A2']
                gid = request.POST['A3']
                cat = request.POST['T1']
                loc = request.POST['T2']
                amt = request.POST['T3']
                s = request.POST['T4']

                call = Expense.objects.get(expense_id=eid)
                call.category = cat
                call.location = loc
                call.amount = amt
                call.save()

                call2 = ExpenseSplit.objects.get(split_id=sid)
                call2.amount = s
                call2.save()

                return HttpResponseRedirect(f"../../group_dashboard/{gid}")
            else:
                return render(request,'edit_expense.html')
        else:
            return HttpResponseRedirect('../autherror/')
    else:
        return HttpResponseRedirect('../autherror/')


def delete_expense(request):
    if request.session.has_key('usertype'):
        usertype = request.session['usertype']
        email = request.session['email']
        if usertype == 'user':
            if request.method == "POST":
                eid = request.POST['D1']
                gid = request.POST['D2']
                user = UserData.objects.get(email=email)
                group = CreateGroup.objects.get(group_id=gid)
                data = Expense.objects.get(expense_id=eid)
                if group.user_id != user.user_id:
                    return HttpResponseRedirect('../autherror/')
                data.delete()
                return HttpResponseRedirect(f'../group_dashboard/{group.group_id}')
            return None
        else:
            return HttpResponseRedirect('../autherror/')
    else:
        return HttpResponseRedirect('../autherror/')


def payment(request):
    if request.session.has_key('usertype'):
        user = request.session['usertype']
        user_email = request.session['email']
        if user == 'user':
            if request.method == "POST":
                gid = request.POST['Q1']
                eid = request.POST['Q2']
                sid = request.POST['Q3']
                group = CreateGroup.objects.get(group_id=gid)
                user = UserData.objects.get(email=user_email)
                expense = Expense.objects.get(expense_id=eid)
                split = ExpenseSplit.objects.get(split_id=sid)
                return render(request,'payment.html',{'user':user,'group':group,'expense':expense,'split':split})

            else:
                return render(request,'payment.html')
        else:
            return HttpResponseRedirect('../autherror/')
    else:
        return HttpResponseRedirect('../autherror/')

def payment1(request):
    if request.session.has_key('usertype'):
        user = request.session['usertype']
        email = request.session['email']
        if user == 'user':
            if request.method == "POST":
                group = request.POST['P1']
                eid = request.POST['P2']
                paid = request.POST['P3']
                amt = request.POST['T1']
                pay = request.POST['T2']
                remark = request.POST['T3']
                group = CreateGroup.objects.get(group_id=group)
                user = UserData.objects.get(email=email)
                expense = Expense.objects.get(expense_id=eid)
                paid = UserData.objects.get(email=paid)
                call = Transition(
                    group=group,
                    user=user,
                    expense_id=expense,
                    paid_to = paid,
                    amount = amt,
                    payment_method=pay,
                    remarks=remark,
                )
                call.save()
                return HttpResponseRedirect(f"../../group_dashboard/{group.group_id}")
            else:
                return render(request,'payment.html')
        else:
            return HttpResponseRedirect('../autherror/')
    else:
        return HttpResponseRedirect('../autherror/')

def delete_payment(request):
    if request.session.has_key('usertype'):
        user = request.session['usertype']
        email = request.session['email']
        if user == 'user':
            if request.method == "POST":
                user = UserData.objects.get(email=email)
                data = Transition.objects.filter(paid_to=user)
                data.delete()
                return HttpResponseRedirect('../user_dashboard')
            else:
                return HttpResponseRedirect('../user_dashboard/')
        else:
            return HttpResponseRedirect('../autherror/')
    else:
        return HttpResponseRedirect('../autherror/')

def login(request):
    if request.method == "POST":
        email = request.POST['T1']
        password = request.POST['T2']
        try:
            obj = Login.objects.get(email=email)
            usertype = obj.usertype
            if not check_password(password,obj.password):
                return render(request,'login.html',{'msg':'No User Found !! Check Password or Email'})
            request.session['email'] = email
            request.session['usertype'] = usertype
            if usertype == 'admin':
                return HttpResponseRedirect('../adminhome/')
            elif usertype == 'user':
                return HttpResponseRedirect('../user_dashboard/')
        except Login.DoesNotExist:
            return render(request,'login.html',{'msg':'No User Found !! Check Password or Email'})
    else:
        return render(request,'login.html')

def adminhome(request):
    if request.session.has_key('usertype'):
        usertype = request.session['usertype']
        if usertype == 'admin':
            return render(request,'adminhome.html')
        else:
            return HttpResponseRedirect('../autherror/')
    else:
        return HttpResponseRedirect('../autherror/')

def user_dashboard(request):
    if request.session.has_key('usertype'):
        user = request.session['usertype']
        email = request.session['email']
        if user == 'user':
            data = UserData.objects.get(email=email)
            group = CreateGroup.objects.filter(user_id=data.user_id)
            member = Members.objects.filter(user=data)
            received = data.payments_received.all()
            return  render(request,'user_dashboard.html',{'data':data,'group':group,'member':member,'received':received})
        else:
              return HttpResponseRedirect('../autherror/')
    else:
        return HttpResponseRedirect('../autherror/')

def logout(request):
    request.session.flush()
    return HttpResponseRedirect('../login/')

def autherror(request):
    return render(request,'autherror.html')




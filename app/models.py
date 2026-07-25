from django.db import models

class Admin(models.Model):
    name = models.CharField(max_length=100)
    email = models.CharField(max_length=100,primary_key=True)
    def __str__(self):
        return self.name

class Login(models.Model):
    email = models.CharField(max_length=100,primary_key=True)
    password = models.CharField(max_length=200)
    usertype = models.CharField(max_length=100)
    def __str__(self):
        return self.email

class UserData(models.Model):
    user_id = models.AutoField(primary_key=True)
    nickname = models.CharField(max_length=100)
    contact = models.CharField(max_length=30)
    address = models.CharField(max_length=100)
    upi_id = models.CharField(max_length=200,blank=True)
    bio = models.TextField(max_length=500, blank=True)
    email = models.CharField(max_length=100,unique=True)
    def __str__(self):
        return self.nickname

class CreateGroup(models.Model):
    group_id = models.AutoField(primary_key=True)
    user_id = models.IntegerField(null=True)
    group_name = models.CharField(max_length=100)
    passkey = models.CharField(max_length=100,unique=True)
    def __str__(self):
        return self.group_name

class Members(models.Model):
    member_id = models.AutoField(primary_key=True)
    user = models.ForeignKey(UserData,on_delete=models.CASCADE)
    group = models.ForeignKey(CreateGroup,on_delete=models.CASCADE)
    def __str__(self):
        return f'{self.user.nickname} on group {self.group.group_name}'

class Expense(models.Model):
    expense_id = models.AutoField(primary_key=True)
    group = models.ForeignKey(CreateGroup,on_delete=models.CASCADE)
    user = models.ForeignKey(UserData,on_delete=models.CASCADE)
    splitwise = (
        ('custom','Custom'),
        ('equal','Equal'),
    )
    splitwise_type = models.CharField(max_length=100,choices=splitwise,default='equal')
    category = models.CharField(max_length=100)
    time = models.DateTimeField(auto_now_add=True)
    location = models.CharField(max_length=200 , null=True)
    amount = models.DecimalField(max_digits=20, decimal_places=2)
    def __str__(self):
        return f'{self.category} on group {self.group.group_name}'


class ExpenseSplit(models.Model):
    split_id = models.AutoField(primary_key=True)
    expense = models.ForeignKey(Expense,on_delete=models.CASCADE)
    user = models.ForeignKey(UserData,on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=20, decimal_places=2)
    approved = models.BooleanField(default=False)
    def __str__(self):
        return f'{self.user.nickname} owns ₹{self.amount}'

class Transition(models.Model):
    transition_id = models.AutoField(primary_key=True)
    group = models.ForeignKey(CreateGroup,on_delete=models.CASCADE)
    user = models.ForeignKey(UserData,on_delete=models.CASCADE,related_name='payments_made')
    paid_to = models.ForeignKey(UserData, on_delete=models.CASCADE, related_name='payments_received', null=True)
    amount = models.DecimalField(max_digits=20, decimal_places=2)
    payment_method = models.CharField(max_length=100)
    expense_id = models.ForeignKey(Expense,on_delete=models.CASCADE)
    remarks = models.CharField(max_length=100)
    def __str__(self):
        return f'{self.user.nickname} Pay amount {self.amount} on group {self.group.group_name}'



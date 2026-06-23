from django.shortcuts import render,redirect
from django.core.mail import send_mail
from .models import stud,studdata,result,Photo
from django.contrib.auth.models import User
from django.contrib.auth import login,logout,authenticate
# Create your views here.
def home(request):
    if request.user.is_authenticated:
        a= studdata.objects.filter(username=request.user.username).first()
        b=int(a.presentdays/250*100)
    if a:
        c = result.objects.filter(roll=a.rollno).first()
    return render(request,'home.html',{'a':a,'b':b,'c':c})
def admins(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')

        stud.objects.create(username=username,password=password)
    return render(request,'admin.html')
def sentemail(request):
     if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        email=request.POST.get("email")
        send_mail(
        subject="Hello from Django",
        message=f"This is a test email.{username}",
        from_email="naveenkumarmurugesan936@gmail.com",
        recipient_list=[email],
        fail_silently=False,
        )
        return render(request,'home.html')
     return render(request,'sign.html')
def main(request):
    return render(request,'main.html')
def mainadmin(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        if username=="admin" and password=="admin":
            return redirect(views)
        else:
            return render(request,'mainadminlog.html',{'msg':" Note: invalid username password"})
    return render(request,'mainadminlog.html')
def userview(request):
    a=studdata.objects.all()
    return render(request,'userview.html',{'a':a})
def mainuser(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        user=authenticate(username=username,password=password)
        if user:
            login(request,user)
            return redirect(home)
        else:
            return render(request,'mainuserlog.html',{'msg':"Note: invalid username password"})
    return render(request,'mainuserlog.html')
def userout(request):
    logout(request)
    return redirect(mainuser)
def signdata(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        studentname=request.POST.get('studentname')
        department=request.POST.get('department')
        rollno=request.POST.get('rollno')
        doj=request.POST.get('doj')
        email=request.POST.get('email')
        sportsachievement=request.POST.get('sportsachievement')
        academicachievement=request.POST.get('academicachievement')
        presentdays=request.POST.get('presentdays')
        studdata.objects.create(username=username,password=password,studentname=studentname,department=department,rollno=rollno,doj=doj,sportsachievement=sportsachievement,academicachievement=academicachievement,presentdays=presentdays)
        user=User.objects.create_user(username=username,password=password,email=email)
        user.save()
        login(request,user)
        return redirect(views)
    return render(request,'signdata.html')
def views(request):
    a=studdata.objects.all()
    return render(request,'view.html',{'a':a})
def updata(request):
    if request.method=='POST':
        studentname=request.POST.get('studentname')
        department=request.POST.get('department')
        rollno=request.POST.get('rollno')
        doj=request.POST.get('doj')
        sportsachievement=request.POST.get('sportsachievement')
        academicachievement=request.POST.get('academicachievement')
        studdata.objects.filter(rollno=rollno).update(studentname=studentname,department=department,rollno=rollno,doj=doj,sportsachievement=sportsachievement,academicachievement=academicachievement)
        return redirect(views)
    return render(request,'update.html')
def up(request,rollno):
    a=studdata.objects.filter(rollno=rollno).first()
    return render(request,'update.html',{'a':a})
def deletedata(request):
    if request.method=='POST':
        studentname=request.POST.get('studentname')
        department=request.POST.get('department')
        rollno=request.POST.get('rollno')
        doj=request.POST.get('doj')
        sportsachievement=request.POST.get('sportsachievement')
        academicachievement=request.POST.get('academicachievement')
        studdata.objects.filter(rollno=rollno).delete()
        return redirect(views)
    return render(request,'delete.html')
def dele(request,rollno):
    a=studdata.objects.filter(rollno=rollno).first()
    return render(request,'delete.html',{'a':a})
def sturesult(request):
    if request.method=='POST':
        studentname=request.POST.get('studentname')
        rollno=request.POST.get('rollno')
        webtechnology=request.POST.get('webtechnology')
        datastructure=request.POST.get('datastructure')
        datascience=request.POST.get('datascience')
        cloudcomputing=request.POST.get('cloudcomputing')
        mobilecomputing=request.POST.get('mobilecomputing')
        total=int(int(webtechnology)+ int(datastructure)+ int(datascience)+ int(cloudcomputing)+ int(mobilecomputing))
        result.objects.create(studentname=studentname,roll=rollno,webtechnology=webtechnology,datastructure=datastructure,datascience=datascience,cloudcomputing=cloudcomputing,mobilecomputing=mobilecomputing,total=total)
        return redirect(resview)
    return render(request,'result.html')
def studentresult(request,roll):
    a=studdata.objects.filter(rollno=roll).first()
    return render(request,'result.html',{'a':a})
def resview(request):
     a=result.objects.all()
     return render(request,'resultview.html',{'a':a})
def addimg(request):
    if request.method=="POST":
        name=request.POST.get('name')
        image=request.FILES['image']
        Photo.objects.create(productname=name,image=image)
        return render(request,'imgaddd.html')
    return render(request,'imgaddd.html')
def display(request):
    a=Photo.objects.all()
    d={"all":a}
    return render(request,'imgaddd.html',d)
def ind(request):
   if request.user.is_authenticated:
        a= studdata.objects.filter(username=request.user.username).first()
        c = result.objects.filter(roll=a.rollno).first()
   return render(request,'indres.html',{'c':c})

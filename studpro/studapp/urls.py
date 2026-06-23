from django.urls import path,include
from .views import home,admins,sentemail,signdata,views,updata,up,deletedata,dele,main,mainadmin,mainuser,userview,userout,sturesult,addimg,display,resview,studentresult,ind

urlpatterns=[
    path('home',home),
    path('admins',admins),
    path('sent',sentemail),
    path('signdata',signdata),
    path('views',views),
    path('updata',updata),
    path('up/<rollno>',up),
    path('deletedata',deletedata),
    path('dele/<rollno>',dele),
    path('main',main),
    path('mainadmin',mainadmin),
    path('mainuser',mainuser),
    path('userview',userview),
    path('userout',userout),
    path('sturesult',sturesult),
    path('studentresult/<roll>',studentresult),
    path('addimg',addimg),
    path('display',display),
    path('resview',resview),
    path('ind',ind)
]
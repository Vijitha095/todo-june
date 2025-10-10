from django.shortcuts import render,redirect
from django.views import View
from django.views.generic import TemplateView,CreateView,ListView,UpdateView,DeleteView
from todoapp.forms import UserRegisterForm,UserLoginForm,TodoForm,TodoEditForm
from django.http import HttpResponse
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from todoapp.models import Todo
from django.urls import reverse_lazy

# Create your views here.
class UserRegisterView(View):
    def get(self,request):
        form=UserRegisterForm()
        return render(request,'register.html',{'form':form})
    def post(self,request):
        form=UserRegisterForm(request.POST)
        print(form)
        if form.is_valid():
            # form.save()  # User.objects.create(**form.cleaned_data)
            User.objects.create_user(**form.cleaned_data)
            messages.success(request,"registration successful")
            return redirect('log_view')
        else:
            messages.warning(request,'Invalid inputs')
            return redirect('reg_view')
        
class UserLoginView(View):
    def get(self,request):
        form=UserLoginForm()
        return render(request,'login.html',{'form':form})
    
    def post(self,request):
        username=request.POST.get("username")
        pasw=request.POST.get("password")
        usertype=request.POST.get("usertype")
        res=authenticate(request,username=username,password=pasw)
        if res:
            login(request,res)
            messages.success(request,'Login successful')
            return redirect("home_view")
        else:
            messages.warning(request,"invalid username or password")
            return redirect("log_view")
        

# class HomeView(View):
#     def get(self,request):
#         if request.user.is_authenticated:
#             todos=Todo.objects.filter(user=request.user).exclude(status="completed")
#             return render(request,'home.html',{'todos':todos})
#         else:
#             messages.warning(request,'You must login first')
#             return render(request,"home.html",{'msg':'no data'})


class HomeView(TemplateView):
    template_name="home.html"

    def get_context_data(self, **kwargs):
        context=super().get_context_data(**kwargs)
        context['todos']=Todo.objects.filter(user=self.request.user).exclude(status="completed")
        return context
    

# class HomeView(ListView):
#     model=Todo
#     context_object_name='todos'
#     template_name="home.html"

#     def get_queryset(self):
#         return Todo.objects.filter(user=self.request.user).exclude(status="completed")


    
# class TodoCreateView(View):
#     def get(self,request):
#         form=TodoForm()
#         return render(request,'todo_create.html',{'form':form})
    
#     def post(self,request):
#         form_instance=TodoForm(request.POST)
#         print(request.user)
#         if form_instance.is_valid():
#             Todo.objects.create(**form_instance.cleaned_data,user=request.user)
#             messages.success(request,'Todo added')
#             return redirect("home_view")



class TodoCreateView(CreateView):
    template_name='todo_create.html'
    form_class=TodoForm
    model=Todo
    # success_url=reverse_lazy('home_view')

    def form_valid(self, form):
        Todo.objects.create(**form.cleaned_data,user=self.request.user)
        messages.success(self.request,'Todo added')
        return redirect("home_view")

    def form_invalid(self, form):
        messages.warning(self.request,"Invalid input")
        return super().form_invalid(form)
    
        
class TodoDeleteView(View):
    def get(self,request,**kwargs):
        todo=Todo.objects.get(id=kwargs.get("id"))
        todo.delete()
        messages.success(request,"Todo deleted")
        return redirect("home_view")
    
# class TodoEditView(View):
#     def get(self,request,**kwargs):
#         todo=Todo.objects.get(id=kwargs.get("id"))
#         form=TodoEditForm(instance=todo)
#         return render(request,'todo_edit.html',{'form':form})
    
#     def post(self,request,**kwargs):
#         todo=Todo.objects.get(id=kwargs.get("id"))
#         form=TodoEditForm(request.POST,instance=todo)
#         if form.is_valid():
#             form.save()
#             messages.success(request,"Todo updated")
#             return redirect("home_view")

class TodoEditView(UpdateView):
    model=Todo
    form_class=TodoEditForm
    template_name='todo_edit.html'
    pk_url_kwarg='id'
    success_url=reverse_lazy('home_view')




        
class LogoutView(View):
    def get(self,request):
        logout(request)
        messages.success(request,'Logout successful')
        return redirect("log_view")
    

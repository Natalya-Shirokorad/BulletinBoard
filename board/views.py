from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, redirect
from django.views.generic import ListView, DetailView, CreateView, UpdateView

from board.forms import PostForm
from board.models import User, Post, Reply


class PostList(ListView):
    model = Post
    template_name = 'board/post_list.html'
    context_object_name = 'posts'


class PostDetail(DetailView):
    model = Post
    template_name = 'board/post_detail.html'
    context_object_name = 'post'

class PostCreate(LoginRequiredMixin, CreateView):
    model = Post
    template_name = 'board/post_create.html'
    form_class = PostForm


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['subject'] = 'Создание объявления'
        return context

    def form_valid(self, form):
        post = form.save(commit=False)
        post.user = self.request.user
        post.save()
        return super().form_valid(form)


class PostUpdate(UpdateView):
    model = Post
    template_name = 'board/post_create.html'
    form_class = PostForm

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['subject'] = "Редактировать объявление"
        return context


class ReplyList(ListView):
    model = Reply
    template_name = 'board/user_reply.html'


# Ввывод главной страницы
def home(request):
    return render(request, 'board/home.html')



# Проверка кода введенного пользователем
def confirm_user(request):
    if "code" in request.POST:
        code = request.POST["code"]
        user = User.objects.filter(code=code)
        if user.exists():
            user.update(is_active=True)
            user.update(code=f"confirm-{user.first().username}")
            return redirect('account_login')
    return render(request, 'account/invalid_code.html')


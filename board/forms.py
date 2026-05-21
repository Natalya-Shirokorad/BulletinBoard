from allauth.account.forms import SignupForm
import secrets #для формирования токинов(кодов)

from django import forms
from django.core.mail import send_mail

from django.conf import settings

from board.models import Post, Reply


class PostForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['title'].label =''
        self.fields['content'].label = ''
        self.fields['category'].label = ''
        self.fields['category'].empty_label='Выберите категорию'


    class Meta:
        model = Post
        fields = ['title', 'content', 'category']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Введите заголовок объявления...'}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Введите содержание объявления...'}),
            'category': forms.Select(attrs={'class': 'form-select'}),
        }


class ReplyForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['content'].label = ''

    class Meta:
        model = Reply
        fields = ['content']
        widgets = {
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2,
                'placeholder': 'Ваш комментарий:...',
                'style': 'resize: none;'
            }),
        }


class ConfirmUserSignupForm(SignupForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].label = ''
        self.fields['email'].label = ''
        self.fields['password1'].label = ''
        self.fields['password2'].label = ''
        self.fields['password1'].help_text = ''
        self.fields['password2'].help_text = ''


    def save(self, request):
        user = super().save(request)
        code = secrets.token_urlsafe(5)
        user.code = code
        user.is_active = False
        user.save()

        send_mail(
            subject = 'Подтверждения регистрации',
            message = f'Код для подтверждения регистрации: {code}',
            from_email = settings.DEFAULT_FROM_EMAIL,
            recipient_list = [user.email],
        )
        return user


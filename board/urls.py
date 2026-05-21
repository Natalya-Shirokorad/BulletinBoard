from django.urls import path

from board.views import confirm_user, home, PostList, PostDetail, PostCreate, PostUpdate

urlpatterns = [
    path('confirm/user', confirm_user, name='confirm_user'),  # активация кода при регистрации
    path('', home, name='home'),  # путь к основной странице сайта
    path('post/', PostList.as_view(), name='post_list'),
    path('post/<int:pk>/', PostDetail.as_view(), name='post_detail'),
    path('post/create/', PostCreate.as_view(), name='post_create'),
    path('post/<int:pk>update/', PostUpdate.as_view(), name='post_update'),
]
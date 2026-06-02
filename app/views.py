from django.shortcuts import redirect, render, get_object_or_404
from .models import News
from django.contrib.auth.decorators import login_required, permission_required
from .forms import CustomUserCreationForm, NewsForm

def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('mainpage')
    else:
        form = CustomUserCreationForm()
    return render(request, 'register.html', {'form': form})


@login_required
def create_news(request):
    if request.method == 'POST':
        form = NewsForm(request.POST, request.FILES)
        if form.is_valid():
            news = form.save(commit=False)
            news.author = request.user.username
            news.save()
            form.save_m2m()
            return redirect('news_detail', news_id=news.id)
    else:
        form = NewsForm()
    return render(request, 'create_news.html', {'form': form})

@permission_required('app.can_edit_news')
def edit_news(request, news_id):
    return render(request, 'edit_news.html',)   
def mainpage(request):
    news_list = News.objects.order_by('-date_publication')
    return render(request, 'mainpage.html', {
        'news_list': news_list,
    })

def news_detail(request, news_id):
    news = get_object_or_404(News, id=news_id)
    return render(request, 'news_detail.html', {
        'news': news,
    })

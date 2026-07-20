from django.views.generic import ListView, CreateView, UpdateView, DetailView, DeleteView
from django.db.models import F
from .models import Service
from django.urls import reverse_lazy
from .forms import ServiceForm

class ServiceListView(ListView):
    model = Service
    template_name = 'products/products-list.html'
    context_object_name = 'products'  # Переменная, которую ждет цикл {% for product in products %}

    def get_queryset(self):
        # Точно так же на лету переименовываем 'title' в 'name' для совместимости с версткой
        return Service.objects.annotate(name=F('title'))


class ServiceCreateView(CreateView):
    model = Service
    form_class = ServiceForm
    template_name = 'products/products-create.html'  # Укажем стандартное имя для шаблона формы
    success_url = reverse_lazy('service_list')  # После создания возвращаем на список услуг


class ServiceDetailView(DetailView):
    model = Service
    template_name = 'products/products-detail.html'


class ServiceUpdateView(UpdateView):
    model = Service
    # Указываем поля, которые можно редактировать (как при создании)
    fields = ['title', 'description', 'price']

    template_name = 'products/products-edit.html'

    # Куда перенаправить пользователя после успешного изменения?
    # Давай отправим его обратно на детальную страницу этой же услуги
    def get_success_url(url):
        return reverse_lazy('service_detail', kwargs={'pk': url.object.pk})


class ServiceDeleteView(DeleteView):
    model = Service
    # Указываем твой готовый шаблон:
    template_name = 'products/products-delete.html'

    # После успешного удаления объекта больше не существует,
    # поэтому перенаправляем пользователя на общий список услуг:
    success_url = reverse_lazy('service_list')  # Замени 'service_list' на имя твоего URL со списком услуг
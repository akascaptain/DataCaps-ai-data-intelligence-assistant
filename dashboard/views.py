from django.views.generic import TemplateView
from datasets.models import Dataset

from django.urls import reverse

class DashboardHomeView(TemplateView):

    template_name = 'dashboard/home.html'


    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        datasets = Dataset.objects.order_by('-uploaded_at')[:3]

        context['upload_url'] = reverse('dataset_upload')

        context['user_name'] = 'Akash'

        context['dataset_count'] = Dataset.objects.count()

        context['record_count'] = 25580

        context['report_count'] = 7

        context['datasets'] = datasets


        return context
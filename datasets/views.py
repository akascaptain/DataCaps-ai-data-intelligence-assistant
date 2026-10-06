from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse

from .forms import DatasetUploadForm
from .models import Dataset


# Create your views here.

# before phase 2 - lesson 10
'''def home(request):
    return HttpResponse("Datasets app is working !!!")'''

# after phase 2 - lesson 10 ---datasets list view---
def home(request):
    datasets = Dataset.objects.order_by('-uploaded_at')

    return render(
        request,
        'datasets/list.html',
        {'datasets': datasets}
    )


# Create the upload view
def upload_dataset(request):

    if request.method == 'POST':
        form = DatasetUploadForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()

            return render(
                request,
                'datasets/upload_success.html'
            )

    else:
        form = DatasetUploadForm()

    return render(
        request,
        'datasets/upload.html',
        {'form': form}
    )


# Create the success view
def upload_success(request):
    return render(
        request,
        'datasets/upload_success.html'
    )


# Create the dataset detail view
def dataset_detail(request, dataset_id):
    dataset = get_object_or_404(Dataset, id=dataset_id)

    return render(
        request,
        'datasets/detail.html',
        {'dataset': dataset}
    )


# Create the delete view
def delete_dataset(request, dataset_id):
    dataset = get_object_or_404(Dataset, id=dataset_id)

    if request.method == 'POST':
        if dataset.file:
            dataset.file.delete(save=False)

        dataset.delete()

        return redirect('datasets-home')

    return render(
        request,
        'datasets/delete_confirm.html',
        {'dataset': dataset}
    )
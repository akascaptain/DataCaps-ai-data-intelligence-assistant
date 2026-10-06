from django.urls import path
from . import views

urlpatterns = [

    # Create the home view
    path('', views.home, name='datasets-home'),

    # Create the upload view
    path('upload/', views.upload_dataset, name='dataset_upload'),

    # Create the upload success view
    path('upload/success/', views.upload_success, name='upload_success'),

    # Create the dataset detail view
    path('<int:dataset_id>/', views.dataset_detail, name='dataset_detail'),

    # Delete dataset view
    path('<int:dataset_id>/delete/', views.delete_dataset, name='dataset_delete'),

]
from django import forms
from .models import Dataset


class DatasetUploadForm(forms.ModelForm):

    class Meta:
        model = Dataset
        fields = ['name', 'file']

    def clean_file(self):
        uploaded_file = self.cleaned_data.get('file')

        if uploaded_file:
            allowed_extensions = ['.csv', '.xlsx', '.xls']

            file_name = uploaded_file.name.lower()

            if not any(file_name.endswith(extension) for extension in allowed_extensions):
                raise forms.ValidationError(
                    'Only CSV and Excel files are allowed.'
                )

        return uploaded_file
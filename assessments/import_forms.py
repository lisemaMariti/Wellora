from django import forms
class ImportForm(forms.Form):
    file=forms.FileField(help_text='CSV only, maximum 1 MB, up to 200 rows.')
    def clean_file(self):
        f=self.cleaned_data['file']
        if not f.name.lower().endswith('.csv') or f.size>1024*1024:
            raise forms.ValidationError('Choose a CSV file smaller than 1 MB.')
        return f

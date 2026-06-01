# from django import forms
# from website.models import Contact, NewsLetter

# class NAmeForm(forms.Form):
#     name = forms.CharField(max_length=255)
#     email = forms.EmailField()
#     subject = forms.CharField(max_length=255)
#     message = forms.CharField(widget=forms.Textarea)

# class ContactForm(forms.ModelForm):
#     class Meta:
#         model = Contact
#         field = '__all__'
#         # field = ['name', 'email']
#         # exclude = ['name']

# class NewsLetterForm(forms.ModdekForm):
#     class Meta:
#         model = NewsLetter
#         field = '__all__'
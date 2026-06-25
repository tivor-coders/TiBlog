from django import forms
from django.core.validators import ValidationError
from .models import Message , Post





class ContactUsForm(forms.Form):
    name = forms.CharField(max_length=10 , label='inter your name')
    text = forms.CharField(max_length=10 , label='Your massage')




    def clean(self):
        name = self.cleaned_data.get('name')
        text = self.cleaned_data.get('text')
        if name == text :
            raise ValidationError('name and text are same' , code = "name_and_text_same")
        






class MessageForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = '__all__'
        widgets = {
            "title":forms.TextInput(attrs={
                'placeholder':'inter your title'
            })
        }
    


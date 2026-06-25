from django import forms
from django.forms import ValidationError
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm



class LoginForm(forms.Form):
    username = forms.CharField(max_length=50,widget=forms.TextInput(attrs={'class':'input100'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class':'input100'}))

    

    def clean_password(self):
        user = authenticate(username = self.cleaned_data.get('username'),password= self.cleaned_data.get('password'))
        if user is not None :
            return self.cleaned_data.get('password')
        raise ValidationError('username or password is not correct ' , code='invalid_info')
        




class RegisterForm(forms.Form):
    username = forms.CharField(max_length=50, widget=forms.TextInput(attrs={'class':'input100', 'placeholder':'Username'}))
    email = forms.EmailField(widget=forms.EmailInput(attrs={'class':'input100', 'placeholder':'Email'}))
    password1 = forms.CharField(widget=forms.PasswordInput(attrs={'class':'input100', 'placeholder':'Password'}))
    password2 = forms.CharField(widget=forms.PasswordInput(attrs={'class':'input100', 'placeholder':'Confirm Password'}))



     # بررسی تکراری نبودن نام کاربری
    def clean_username(self):
        username = self.cleaned_data.get('username')
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError("این نام کاربری قبلاً انتخاب شده است.")
        return username
    




    # بررسی مطابقت دو رمز عبور
    def clean(self):
        cleaned_data = super().clean()
        password1 = cleaned_data.get("password1")
        password2 = cleaned_data.get("password2")

        if password1 and password2 and password1 != password2:
            raise forms.ValidationError("رمزهای عبور با هم مطابقت ندارند.")
        return cleaned_data



 


class EditForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ('first_name','last_name','email')
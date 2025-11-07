from django import forms


class LoginForm(forms.Form):
    username = forms.CharField(max_length=150, required=True)
    password = forms.CharField(widget=forms.PasswordInput, required=True)
    
    
    def validate_username(self):
        username = self.cleaned_data.get('username')
        if not username:
            raise forms.ValidationError("Username est requis.")
        return username

    def validate_password(self):
        password = self.cleaned_data.get('password')
        if not password:
            raise forms.ValidationError("Mot de passe est requis.")
        return password
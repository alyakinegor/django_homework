from django import forms


class AnketForm(forms.Form):
    name = forms.CharField()
    surname = forms.CharField()
    age = forms.IntegerField(widget=forms.NumberInput(), min_value=0)
    email = forms.EmailField()
    gender = forms.ChoiceField(choices=[('male', 'мужской'), ('female', 'женский')])
    adress = forms.CharField()
    is_agree = forms.CharField(widget=forms.CheckboxInput(), label='Включить уведомления?', required=False)

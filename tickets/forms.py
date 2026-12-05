from datetime import date

from django import forms


class CheckoutForm(forms.Form):
    name = forms.CharField(label="Nome completo", max_length=120)
    email = forms.EmailField(label="E-mail")
    visit_date = forms.DateField(
        label="Data da visita",
        widget=forms.DateInput(attrs={"type": "date"}),
    )

    def clean_visit_date(self):
        d = self.cleaned_data["visit_date"]
        if d < date.today():
            raise forms.ValidationError("Escolha uma data a partir de hoje.")
        return d

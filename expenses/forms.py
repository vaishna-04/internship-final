from django import forms
from .models import Expense

class ExpenseForm(forms.ModelForm):
    date = forms.DateField(
        widget=forms.DateInput(
            attrs={
                'type': 'date',   # 👈 THIS adds date picker
                'class': 'form-control'
            }
        )
    )

    class Meta:
        model = Expense
        fields = ['title', 'amount', 'category', 'date']

    def clean_amount(self):
        amount = self.cleaned_data.get('amount')
        if amount <= 0:
            raise forms.ValidationError("Amount must be greater than 0")
        return amount

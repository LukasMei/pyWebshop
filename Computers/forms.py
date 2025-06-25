from django import forms
from .models import Computer, Comment


class ComputerForm(forms.ModelForm):

    class Meta:
        model = Computer
        fields = ['brand', 'type', 'operating_system', 'memory', 'serial_number']
        widgets = {
            'brand': forms.Select(choices=Computer.BRANDS),
            'type': forms.Select(choices=Computer.TYPES),
            'operating_system': forms.Select(choices=Computer.OPERATING_SYSTEMS),
            'user': forms.HiddenInput(),
        }


class CommentForm(forms.ModelForm):

    class Meta:
        model = Comment
        fields = ['text']
        widgets = {
            'user': forms.HiddenInput(),
            'computer': forms.HiddenInput(),
        }
from django import forms
from .models import MensagemContato, Produto


class MensagemContatoForm(forms.ModelForm):
    class Meta:
        model = MensagemContato
        fields = [
            'nome',
            'email',
            'mensagem'
        ]

        widgets = {
            'nome': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Digite seu nome'
            }),

            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Digite seu e-mail'
            }),

            'mensagem': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Digite sua mensagem',
                'rows': 5
            }),
        }

class ProdutoForm(forms.ModelForm):
    class Meta:
        model = Produto

        fields = [
            'nome',
            'descricao',
            'preco',
            'imagem',
            'categoria',
            'estoque',
            'destaque',
            'ativo'
        ]

        widgets = {
            'nome': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nome do produto'
            }),

            'descricao': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Descrição do produto',
                'rows': 4
            }),

            'preco': forms.NumberInput(attrs={
                'class': 'form-control',
                'step': '0.01'
            }),

            'imagem': forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),

            'categoria': forms.Select(attrs={
                'class': 'form-control'
            }),

            'estoque': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '0'
            }),

            'destaque': forms.CheckboxInput(),

            'ativo': forms.CheckboxInput(),
        }
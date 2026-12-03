from django import forms


# Full class strings so Tailwind picks them up when scanning this file.
FIELD = (
    'w-full rounded-[10px] border border-line bg-night px-3.5 text-base text-paper '
    'placeholder:text-muted/60 focus:outline-none focus:border-accent-light '
    'focus:ring-3 focus:ring-accent-light/25 aria-[invalid=true]:border-malt'
)
INPUT = f'{FIELD} h-12'


class ContactForm(forms.Form):
    first_name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={'class': INPUT, 'autocomplete': 'given-name'}),
    )
    last_name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={'class': INPUT, 'autocomplete': 'family-name'}),
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={'class': INPUT, 'autocomplete': 'email'}),
    )
    message = forms.CharField(
        max_length=5000,
        help_text='Les informations saisies sont utilisées uniquement par moi pour répondre à votre demande.',
        widget=forms.Textarea(attrs={
            'rows': 6,
            'class': f'{FIELD} block resize-y py-3',
            'placeholder': 'Tell me about your project… | Votre question ',
        }),
    )

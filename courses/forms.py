from django import forms

from .models import BookingRequest, Review


class BookingRequestForm(forms.ModelForm):
    banquet_date = forms.DateField(
        label="Дата начала банкета",
        input_formats=["%d.%m.%Y", "%Y-%m-%d"],
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "ДД.ММ.ГГГГ",
            }
        ),
    )

    class Meta:
        model = BookingRequest
        fields = ["room_type", "banquet_date", "payment_method"]
        widgets = {
            "room_type": forms.Select(attrs={"class": "form-select"}),
            "payment_method": forms.Select(attrs={"class": "form-select"}),
        }


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ["text"]
        widgets = {
            "text": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 5,
                    "placeholder": "Расскажите о проведённом банкете…",
                }
            ),
        }


class AdminStatusForm(forms.ModelForm):
    class Meta:
        model = BookingRequest
        fields = ["status"]
        widgets = {
            "status": forms.Select(attrs={"class": "form-select"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        allowed = {
            BookingRequest.Status.ASSIGNED,
            BookingRequest.Status.COMPLETED,
        }
        self.fields["status"].choices = [
            (value, label)
            for value, label in BookingRequest.Status.choices
            if value in {s.value for s in allowed}
        ]

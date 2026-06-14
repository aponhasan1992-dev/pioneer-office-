from django.template.loader import render_to_string
from weasyprint import HTML


class PDFService:
    @staticmethod
    def render(template, context, request):
        html_string = render_to_string(template, context)

        return HTML(
            string=html_string,
            base_url=request.build_absolute_uri("/")
        ).write_pdf()
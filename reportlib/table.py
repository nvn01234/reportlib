from reportlib.utils import template_loader


class Table:
    def __init__(self, template_name, data, context):
        self.template = template_loader.get_template(template_name)
        self.data = data
        self._context = context

    @property
    def context(self):
        return {
            'data': self.data,
            **self._context
        }

    @property
    def as_html(self):
        return self.template.render(self.context)

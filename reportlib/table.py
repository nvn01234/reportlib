from reportlib.utils.templating import template_loader


class Table:
    def __init__(self, df, context=None, template_name=None, **kwargs):
        self.template_name = template_name
        self.df = df
        self._context = context or {}
        self.kwargs = kwargs

    @property
    def context(self):
        return {
            'df': self.df,
            **self._context
        }

    @property
    def as_html(self):
        if self.template_name is None:
            return self.df.to_html(**self.kwargs)
        else:
            return template_loader.get_template(self.template_name).render(self.context)

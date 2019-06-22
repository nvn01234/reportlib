import os
from os.path import dirname

from reportlib.table import Table
from reportlib.utils import template_loader


class Generator:
    def __init__(self, context=None, template_name='base/base.html'):
        self.template = template_loader.get_template(template_name)

        self._tables = []
        self._context = context or {}

    def add_table(self, df, template_name=None, **kwargs):
        table = Table(
            df=df,
            context=self._context,
            template_name=template_name,
            **kwargs
        )
        self._tables.append(table)

    @property
    def context(self):
        return {
            'tables': self._tables,
            **self._context,
        }

    def render_html(self, output_path=None, email_config=None, minify=False):
        html_string = self.template.render(self.context)
        if minify:
            import htmlmin
            html_string = htmlmin.minify(
                html_string,
                remove_comments=True,
                remove_empty_space=True,
                reduce_boolean_attributes=True,
                reduce_empty_attributes=True,
                remove_optional_attribute_quotes=True,
                convert_charrefs=True,
            )
        if output_path:
            os.makedirs(dirname(os.path.abspath(output_path)), exist_ok=True)
            with open(output_path, 'w') as f:
                f.write(html_string)
        if email_config:
            from tkmail.tkmail import Email
            email = Email('smtp.gmail.com', 587, email_config['smtp']['username'], email_config['smtp']['pwd'])
            email.send_mail(
                '{} <{}>'.format(email_config['from'], email_config['smtp']['username']),
                email_config['to'],
                email_config['subject'],
                html_string,
                email_config['cc'],
                files=email_config.get('files')
            )
        return html_string

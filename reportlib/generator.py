import os
from os.path import dirname

# noinspection PyUnresolvedReferences
import datalabframework as dlf
import htmlmin
import yaml

from reportlib.utils.environ import EnvironParser
from reportlib.utils.mailing import send_email
from reportlib.utils.monkey_patch import patch
from reportlib.utils.templating import template_loader

patch()


class Generator:
    template_name = 'base/base.html'

    def __init__(self):
        print("Parsing environment")
        self.options = EnvironParser().parse()

        print("Loading engine")
        self.engine = self._load_project(self.options)

        self.template = template_loader.get_template(self.template_name)
        self.context = {
            'title': '',
            'tables': [],
            'extras': {},
        }

    def _load_project(self, options):
        dlf.project.load(options.get('METADATA_PROFILE', 'default'))
        return dlf.project.engine()

    def run(self):
        print("Preparing data")
        self.prepare_data()

        print("Rendering html")
        html_string = self.render_html()

        self.write_to_file(html_string)
        self.send_email(html_string)

    def write_to_file(self, html_string):
        output_path = self.options.get('HTML_OUTPUT_PATH')
        if output_path:
            print("Writing html to file")
            os.makedirs(dirname(os.path.abspath(output_path)), exist_ok=True)
            with open(output_path, 'w') as f:
                f.write(html_string)

    def send_email(self, html_string):
        email_cfg_path = self.options.get('EMAIL_CONFIG_PATH')
        email_env = self.options.get('EMAIL_ENV')
        if email_cfg_path and email_env:
            with open(email_cfg_path, 'r') as f:
                email_cfgs = yaml.load(f)
            if email_env in email_cfgs:
                print("Sending email")
                send_email(email_cfgs[email_env], html_string)
            else:
                print(f"email_env = {email_env} not exists. Available env: {' '.join(email_cfgs.keys())}")

    def prepare_data(self):
        """ Update self.context """
        raise NotImplementedError()

    def render_html(self):
        html_string = self.template.render(self.context)
        html_string = htmlmin.minify(
            html_string,
            remove_comments=True,
            remove_empty_space=True,
            reduce_boolean_attributes=True,
            reduce_empty_attributes=True,
            remove_optional_attribute_quotes=True,
            convert_charrefs=True,
        )
        return html_string


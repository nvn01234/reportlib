import os
from os.path import dirname, join, exists

from jinja2 import Environment, FileSystemLoader

__all__ = ['template_loader']


class TemplateLoader:
    def __init__(self):
        template_dirs = {
            join(dirname(dirname(dirname(__file__))), 'templates'),
        }
        if exists(join(os.getcwd(), 'templates')):
            template_dirs.add(join(os.getcwd(), 'templates'))

        loader = FileSystemLoader(template_dirs)
        self.env = Environment(loader=loader, trim_blocks=True)

    def get_template(self, template_name):
        return self.env.get_template(template_name)


template_loader = TemplateLoader()

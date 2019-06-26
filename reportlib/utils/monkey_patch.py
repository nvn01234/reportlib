from pandas import DataFrame, IndexSlice
from IPython.display import display, HTML
from pandas.io.formats.style import Styler as BaseStyler

from reportlib.utils.templating import template_loader

__all__ = ['patch']


def patch_pandas():
    def show(self, *args, **kwargs):
        display(HTML(self.to_html(*args, **kwargs)))

    DataFrame.show = show


class Styler(BaseStyler):
    template = template_loader.get_template('base/table.html')

    def highlight(self, *args, **kwargs):
        return self.applymap(lambda x: 'background-color: #c9daf7; color: black;', *args, **kwargs)

    def highlight_indexes(self, *args):
        return self.highlight(subset=IndexSlice.__getitem__(*args))

    def show(self, **kwargs):
        kwargs['show'] = True
        display(HTML(self.render(**kwargs)))


def patch_styler():
    def style(self):
        return Styler(self)

    setattr(DataFrame, 'style', property(style))


def patch():
    patch_pandas()
    patch_styler()

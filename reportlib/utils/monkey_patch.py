import pandas as pd
from IPython.display import display, HTML
from pandas.io.formats.style import Styler

from reportlib.utils.templating import template_loader

__all__ = ['patch']


def patch_pandas_show():
    def show(self, *args, **kwargs):
        display(HTML(self.to_html(*args, **kwargs)))

    pd.DataFrame.show = show


def patch_styler_hightlight():
    def highlight(self, *args, **kwargs):
        return self.applymap(lambda x: 'background-color: #c9daf7; color: black;', *args, **kwargs)

    def highlight_indexes(self, *args):
        return self.highlight(subset=pd.IndexSlice.__getitem__(*args))

    Styler.highlight = highlight
    Styler.highlight_indexes = highlight_indexes


def patch_styler_show():
    def show(self, **kwargs):
        display(HTML(self.render(**kwargs)))

    Styler.show = show
    Styler.template = template_loader.get_template('base/table.html')


def patch():
    patch_pandas_show()
    patch_styler_hightlight()
    patch_styler_show()

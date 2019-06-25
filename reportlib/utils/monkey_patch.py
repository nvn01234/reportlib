import pandas as pd
from IPython.display import display, HTML
from pandas.io.formats.style import Styler
from pyspark.sql import dataframe

from reportlib.utils.templating import template_loader

__all__ = ['patch']


def patch_pandas_show():
    def show(self, *args, **kwargs):
        display(HTML(self.to_html(*args, **kwargs)))
        return self

    pd.DataFrame.show = show


def patch_styler_hightlight():
    def highlight(self, *args, **kwargs):
        return self.applymap(lambda x: 'background-color: #c9daf7; color: black;', *args, **kwargs)

    def highlight_indexes(self, indexes, *args):
        return self.highlight(subset=pd.IndexSlice[indexes, *args])

    Styler.highlight = highlight
    Styler.highlight_indexes = highlight_indexes


def patch_styler_show():
    def show(self, **kwargs):
        display(HTML(self.render(**kwargs)))
        return self

    Styler.show = show


def patch_styler_render():
    origin_func = Styler.render.__get__

    def render(self, **kwargs):
        if 'head' in kwargs and isinstance(kwargs['head'], str):
            kwargs['head_context'] = kwargs.get('head_context') or {}
        return origin_func(self, **kwargs)

    Styler.template = template_loader.get_template('base/table.html')
    Styler.render = render


def patch_pyspark_show():
    origin_func = dataframe.DataFrame.show.__get__

    def show(self, *args, **kwargs):
        origin_func(self)(*args, **kwargs)
        return self

    dataframe.DataFrame.show = show


def patch():
    patch_pandas_show()
    patch_styler_hightlight()
    patch_styler_show()
    patch_styler_render()
    patch_pyspark_show()

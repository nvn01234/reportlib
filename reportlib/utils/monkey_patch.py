import pandas as pd
from IPython.display import display, HTML
from pandas.io.formats.style import Styler
from pyspark.sql import dataframe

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
    patch_pyspark_show()

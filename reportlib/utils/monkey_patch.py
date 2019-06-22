# noinspection PyUnresolvedReferences,PyPackageRequirements
from IPython.display import display, HTML, Javascript
from pandas import DataFrame

__all__ = ['patch']


def show(self, **kwargs):
    display(HTML(self.to_html(**kwargs)))
    return self


def patch():
    DataFrame.show = show

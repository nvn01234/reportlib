__all__ = ['patch', 'patch_pandas', 'patch_pyspark']


def patch_pandas():
    def show(self, *args, **kwargs):
        from IPython.display import display, HTML
        display(HTML(self.to_html(*args, **kwargs)))
        return self

    from pandas import DataFrame
    DataFrame.show = show


def patch_pyspark():
    def show(self, *args, **kwargs):
        self.show(*args, **kwargs)
        return self

    from pyspark.sql.dataframe import DataFrame
    DataFrame.show = show


def patch():
    patch_pandas()
    patch_pyspark()

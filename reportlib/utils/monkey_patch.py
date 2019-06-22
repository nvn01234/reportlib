__all__ = ['patch', 'patch_pandas', 'patch_pyspark']


def patch_pandas():
    def show(self, *args, **kwargs):
        from IPython.display import display, HTML
        display(HTML(self.to_html(*args, **kwargs)))
        return self

    from pandas import DataFrame
    DataFrame.show = show


def patch_pyspark():
    from pyspark.sql.dataframe import DataFrame
    origin_func = DataFrame.show.__get__

    def show(self, *args, **kwargs):
        origin_func(self)(*args, **kwargs)
        return self

    DataFrame.show = show


def patch():
    patch_pandas()
    patch_pyspark()

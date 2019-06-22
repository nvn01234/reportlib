from sys import modules

__all__ = ['patch']


patchs = []

if 'IPython.display' in modules and 'pandas' in modules:
    import pandas
    from IPython.display import display, HTML

    def patch_pandas_show():
        def show(self, *args, **kwargs):
            display(HTML(self.to_html(*args, **kwargs)))
            return self

        pandas.DataFrame.show = show

    patchs.append(patch_pandas_show)

if 'pyspark.sql' in modules:
    from pyspark.sql import dataframe

    def patch_pyspark_show():
        origin_func = dataframe.DataFrame.show.__get__

        def show(self, *args, **kwargs):
            origin_func(self)(*args, **kwargs)
            return self

        dataframe.DataFrame.show = show

    patchs.append(patch_pyspark_show)


def patch():
    for func in patchs:
        func()

from os import environ
from datetime import datetime


class EnvironParser:
    def __init__(self, date_fmt='%Y-%m-%d', month_fmt='%Y-%m', year_fmt='%Y'):
        from dateutil import rrule
        self.date_fmt = date_fmt
        self.month_fmt = month_fmt
        self.year_fmt = year_fmt

        self._datetime_options = [
            ('DATE', date_fmt),
            ('MONTH', month_fmt),
            ('YEAR', year_fmt),
        ]

        self._range_options = [
            ('DATE_RANGE', date_fmt, rrule.DAILY),
            ('MONTH_RANGE', month_fmt, rrule.MONTHLY),
            ('YEAR_RANGE', year_fmt, rrule.YEARLY),
        ]

        self._copy_options = ['EMAIL_ENV', 'METADATA_PROFILE']
        self._list_options = ['CUBE_NAME', 'ALLOW_STORAGE']

    def parse(self):
        from dateutil import rrule
        options = {}
        for key, fmt in self._datetime_options:
            if key in environ:
                options[key] = datetime.strptime(environ[key], fmt)

        for key, fmt, freq in self._range_options:
            if key in environ:
                start, end = map(lambda s: datetime.strptime(s, fmt), environ[key].split(',', 1))
                options[key] = list(rrule.rrule(freq, dtstart=start, until=end))

        for key in self._copy_options:
            if key in environ:
                options[key] = environ[key]

        for key in self._list_options:
            if key in environ:
                options[key] = environ[key].split(',')
        return options

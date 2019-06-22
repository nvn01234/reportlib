# reportlib
Generator HTML from pandas via Jinja2

# Usage
## Project structure
```
root
 |-templates
 |  |-table_1.html
 |  |-report.html
 |-report.py
 ...
```

## Basic usage
```python
"""report.py"""

import pandas as pd
from reportlib import Generator

# Prepare data
data = pd.DataFrame([])

generator = Generator(
    context={
        # anything you wanna use in report.html and table_1.html
        'title': 'Report name',  # (Optional) Report name
        'extras': {},  # (Optional) Extra information, display just below the report name
        # ... Other contexts
    },
    template_name='report.html',  # (Optional) if you wannna use another template, default is 'base/base.html'
)

# Add tables
generator.add_table('table_1.html', data)

# Render html only
html_string = generator.render_html()

# Render html and write to file
html_string = generator.render_html(output_path='report.html')

# Render html and send email using tkmail
email_config = {
    'smtp': {
        'username': '',
        'pwd': '',
    },
    'subject': '',
    'from': '',
    'to': '',
    'cc': [],
    'files': [],  # (optional) attachments, file paths
}
html_string = generator.render_html(email_config=email_config)
```

```html
<!-- table_1.html -->
<table class="table">
    <thead>
        <tr>
            <th>{{ data.index.name | default('', true) }}</th>
            {% for column in data.columns %}
                <th>{{ column }}</th>
            {% endfor %}
        </tr>
    </thead>
    <tbody>
        {% for row in data.itertuples() %}
            <tr>
                {% for cell in row|list %}
                    <td>{{ cell }}</td>
                {% endfor %}
            </tr>
        {% endfor %}
    </tbody>
</table>
```
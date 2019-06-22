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
import numpy as np
from reportlib import Generator

# Prepare data
df = pd.DataFrame(np.random.randn(8, 4))

generator = Generator(
    context={
        # anything you wanna use in report.html and table_1.html
        'title': 'Report name',  # (Optional) Report name
        'extras': {},  # (Optional) Extra information, display just below the report name
        # ... Other contexts
    },
    # template_name='custom_template.html',  # (Optional) Your custom HTML template. Default: 'base/base.html'
)

# Add tables
generator.add_table(
    df=df,
    # template_name='custom_table.html',  # (Optional) Your custom template for this table. Default: df.to_html()
    # ... Other kwargs for df.to_html() if you dont use template_name
)

# Render html only
html_string = generator.render_html()

# Render html and write to file
html_string = generator.render_html(output_path='output.html')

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
    'files': [],  # (optional) Absolute paths of your attachments
}
html_string = generator.render_html(email_config=email_config)
```

```html
<!-- An example of custom_template.html -->
{% extends 'base/base.html' %}

<!-- Add custom styles but keep base styles -->
{% block styles %}
    {{ block.super }}
    <style>
        .custom-css {
            
        }    
    </style>
{% endblock %}
```

```html
<!-- An example of custom_table.html -->
<table>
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
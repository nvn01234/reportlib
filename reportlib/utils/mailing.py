from tkmail.tkmail import Email


def send_email(email_config, content=''):
    email = Email('smtp.gmail.com', 587, email_config['smtp']['username'], email_config['smtp']['pwd'])
    email.send_mail(
        '{} <{}>'.format(email_config['from'], email_config['smtp']['username']),
        email_config['to'],
        email_config['subject'],
        content,
        cc=email_config.get('cc', []),
        bcc=email_config.get('bcc', []),
        files=email_config.get('files'),
    )

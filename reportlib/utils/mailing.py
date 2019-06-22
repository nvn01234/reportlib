def send_email(email_config, content='', files=None):
    from tkmail.tkmail import Email
    email = Email('smtp.gmail.com', 587, email_config['smtp']['username'], email_config['smtp']['pwd'])
    email.send_mail(
        '{} <{}>'.format(email_config['from'], email_config['smtp']['username']),
        email_config['to'],
        email_config['subject'],
        content,
        email_config['cc'],
        files=files,
    )

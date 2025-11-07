from config.settings import DEBUG

def data_template(request):
    return {'debug': DEBUG}
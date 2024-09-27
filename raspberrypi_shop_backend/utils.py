def ip_whitelist(request):
    white_list = ['172.25.0.1', '0.0.0.0', 'localhost', '89.46.33.193']
    if request.META["REMOTE_ADDR"] in white_list:
        return True

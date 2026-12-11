port=input('Enter port number: ')
if int(port) > 5000 and int(port) < 6000:
    app="CRM"
else:
    app="demoApp"
    print(f'App name is:{app} running on port {port}')
    
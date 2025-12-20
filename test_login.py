import requests

url = 'http://127.0.0.1:5000/login'
cred = {'username':'admin','password':'adminpass'}

s = requests.Session()
r = s.post(url, data=cred)
print('status_code:', r.status_code)
print('url after POST:', r.url)
print('response length:', len(r.text))
# print small excerpt
print(r.text[:1000])

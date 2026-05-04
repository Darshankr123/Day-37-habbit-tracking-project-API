import requests
import datetime as dt

#  https://pixe.la/v1/users -d '{"token":"thisissecret", "username":"a-know", "agreeTermsOfService":"yes", "notMinor":"yes"}'
# {"message":"Success.","isSuccess":true}

USERNAME = "darshankr"
TOKEN = "kjher82as78324bjae8728349024ndhiwe798"

pixela_endpoint = "https://pixe.la/v1/users"

user_params = {
    'token':USERNAME,
    'username':TOKEN,
    'agreeTermsOfService':"yes",
    'notMinor':"yes"
}

# resposne = requests.post(url=pixela_endpoint,json=user_params)
# resposne.raise_for_status()
# print(resposne.text)

graph_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs"

graph_config = {
    # "id":"graph1",
    # "name":"Cycling graph",
    # "unit":"km",
    # "type":"float",
    "color":"ichou"
}
headers = {
    'X-USER-TOKEN': 'kjher82as78324bjae8728349024ndhiwe798'
}

# response = requests.post(url=graph_endpoint,json=graph_config,headers=headers)
# print(response.text)

post_activity_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs/graph1"

today = dt.datetime.now()
formatted_date = today.strftime("%Y%m%d")

activity_config = {
    'date': formatted_date,
    'quantity':'10'
}

# response = requests.post(url=post_activity_endpoint,headers=headers,json=activity_config)
# print(response.text)

# update graph
# response = requests.put(url=post_activity_endpoint,headers=headers,json=graph_config)
# print(response.text)

# update pixel
new_pixel_data = {
    "quantity":"2.5",

}
# response = requests.delete(url=f"{pixela_endpoint}/{USERNAME}/graphs/graph1/{formatted_date}",json=new_pixel_data,headers=headers)
print(response.text)

# delete pixel
# response = requests.delete(url=f"{pixela_endpoint}/{USERNAME}/graphs/graph1/{formatted_date}",headers=headers)
print(response.text)



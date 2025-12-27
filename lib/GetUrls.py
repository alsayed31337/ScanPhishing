import json
import requests

def gettingUrlsFromUrlScan(urls):
	response = requests.get("https://urlscan.io/json/live/")
	responeJson = json.loads(response.text)
	for result in responeJson["results"]:
		urls.append(result["task"]["url"])
	return urls
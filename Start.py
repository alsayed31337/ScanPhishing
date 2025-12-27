import requests
import threading
from time import sleep
from queue import Queue

from lib import Common
from lib import GetUrls
from lib import FilterUrls

def animate():
	while True:
		if done:
			break
		Common.printUsingSys('\r' + Common.getRandomColour() + Common.loadingAnimationArray[int(int(percentage)/10)] + f" ({round(percentage, 1)}){Common.resetColouring}")
	Common.printUsingSys('\nDone!\n')


def threader():
	global done, percentage, doneSites, totalSites
	while True:
		Url = queue.get()
		indexOf(Url)
		queue.task_done()
		doneSites += 1
		percentage = (doneSites/totalSites) * 100 if totalSites != 0 else 0
		if int(percentage) >= 100:
			sleep(0.1)
			done = True


def indexOfSites(Urls):
	global totalSites
	print("Progress of finding index of")
	for Url in Urls:
		queue.put(Url)
	totalSites = queue.qsize()
	thread = threading.Thread(target=animate)
	thread.start()
	thread.join()
	return Urls


def indexOf(Url):
	Urls = []
	for FolderNumber in range(0, len(Url.split("//")[1].split("?")[0].split("/"))):
		try:
			Response = requests.get(Url.split("?")[0] + "/" + ("../" * FolderNumber), timeout=2)
		except:
			break
		if "index of /".lower() in Response.text.lower():
			Urls.append(Url.split("?")[0] + "/" + ("../" * FolderNumber) + "\n")
	with write_lock:
		for _Url in Urls:
			f = open(f"{Common.scanPhishingPath}Found/indexof.txt", mode="a")
			f.write(_Url)
			f.close()


def main():
	urls = []
	try:
		print("To exit press ctrl + c")
		while True:
			urls = GetUrls.gettingUrlsFromUrlScan(urls)
			Common.printUsingSys("\r" + Common.getRandomColour() + str(int(len(urls)/16))+ ")" + str(len(urls)) + Common.resetColouring)
			sleep(30)
	except:
		Common.clearScreen()
		urls = FilterUrls.combinedFilters(urls)
		if Common.websitesConfig["IndexOf"]:
			for _ in range(50):
				thread = threading.Thread(target=threader)
				thread.daemon = True
				thread.start()
			urls = indexOfSites(urls)
			queue.join()
		if Common.websitesConfig["OtherSites"]:
			FilterUrls.otherSites(urls)
		

if __name__ == "__main__":
	write_lock = threading.Lock()
	queue = Queue()
	done = False
	percentage = 0.0
	doneSites = 0
	totalSites = 0

	Common.clearScreen()
	main()

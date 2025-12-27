from lib import Common

def clearUnNeededSites(urls):
	firstNumberLens = len(urls)
	urls = list(dict.fromkeys(urls))
	print(Common.colourfulPrinting(f"Number of Duplicated sites: {firstNumberLens - len(urls)}"))
	return urls


def whiteListed(urls):
	firstNumberLens = len(urls)
	whiteListedDomains = open(Common.scanPhishingPath + "/Domains/WhiteListed.sf").read().splitlines()
	for url in urls:
		domain = url.split("//")[1].split("/")[0]
		if domain in whiteListedDomains:
			urls.remove(url)
	print(Common.colourfulPrinting(f"Number of WhiteListed sites: {firstNumberLens - len(urls)}"))
	return urls


def downloadSites(urls):
	firstNumberLens = len(urls)
	downloadSitesDomains = open(Common.scanPhishingPath + "/Domains/DownloadSites.sf").read().splitlines()
	for url in urls:
		domain = url.split("//")[1].split("/")[0]
		if domain in downloadSitesDomains:
			Common.writeToFile(f"{Common.scanPhishingPath}/Found/download.txt", url)
			urls.remove(url)
	print(Common.colourfulPrinting(f"Number of DownloadSites sites: {firstNumberLens - len(urls)}"))
	return urls


def docsSites(urls):
	firstNumberLens = len(urls)
	docsSitesDomains = open(Common.scanPhishingPath + "/Domains/DocsSites.sf").read().splitlines()
	for url in urls:
		domain = url.split("//")[1].split("/")[0]
		if domain in docsSitesDomains:
			Common.writeToFile(f"{Common.scanPhishingPath}/Found/doc.txt", url)
			urls.remove(url)
	print(Common.colourfulPrinting(f"Number of DocsSites sites: {firstNumberLens - len(urls)}"))
	return urls


def shortCutSites(urls):
	firstNumberLens = len(urls)
	shortCutSitesDomains = open(Common.scanPhishingPath + "/Domains/ShortCutSites.sf").read().splitlines()
	for url in urls:
		domain = url.split("//")[1].split("/")[0]
		if domain in shortCutSitesDomains:
			Common.writeToFile(f"{Common.scanPhishingPath}/Found/shortcut.txt", url)
			urls.remove(url)
	print(Common.colourfulPrinting(f"Number of ShortCutSites sites: {firstNumberLens - len(urls)}"))
	return urls


def videoSites(urls):
	firstNumberLens = len(urls)
	videoSitesDomains = open(Common.scanPhishingPath + "/Domains/VideoSites.sf").read().splitlines()
	for url in urls:
		domain = url.split("//")[1].split("/")[0]
		if domain in videoSitesDomains:
			Common.writeToFile(f"{Common.scanPhishingPath}/Found/videosites.txt", url)
			urls.remove(url)
	print(Common.colourfulPrinting(f"Number of VideoSites sites: {firstNumberLens - len(urls)}"))
	return urls


def mightBePhishing(urls):
	firstNumberLens = len(urls)
	mightBePhishingSites = open(f"{Common.scanPhishingPath}/Domains/MightBePhishing.sf").read().splitlines()
	for url in urls:
		for word in mightBePhishingSites:
			if word in url:
				Common.writeToFile(f"{Common.scanPhishingPath}/Found/mightbephishing.txt", url)
				urls.remove(url)
				break
	print(Common.colourfulPrinting(f"Number of MightBePhishing sites: {firstNumberLens - len(urls)}"))
	return urls


def otherSites(urls):
	print(Common.colourfulPrinting(f"Number of Other sites: {len(urls)}"))
	for url in urls:
		Common.writeToFile(f"{Common.scanPhishingPath}/Found/other.txt", url)


def mightBeInteresting(urls):
	firstNumberLens = len(urls)
	mightBeInterestingSites = open(f"{Common.scanPhishingPath}/Domains/MightBeInteresting.sf").read().splitlines()
	for url in urls:
		for word in mightBeInterestingSites:
			if word in url:
				Common.writeToFile(f"{Common.scanPhishingPath}/Found/mightbeinteresting.txt", url)
				urls.remove(url)
				break
	print(Common.colourfulPrinting(f"Number of MightBeInteresting sites: {firstNumberLens - len(urls)}"))
	return urls


def combinedFilters(urls):
	urls = clearUnNeededSites(urls)
	urls = whiteListed(urls)
	if Common.websitesConfig["VideoSites"]:
		urls = videoSites(urls)
	if Common.websitesConfig["DocsSites"]:
		urls = docsSites(urls)
	if Common.websitesConfig["ShortCutSites"]:
		urls = shortCutSites(urls)
	if Common.websitesConfig["DownloadSites"]:
		urls = downloadSites(urls)
	if Common.websitesConfig["MightBePhishing"]:
		urls = mightBePhishing(urls)
	if Common.websitesConfig["MightBeInteresting"]:
		urls = mightBeInteresting(urls)
	return urls
    
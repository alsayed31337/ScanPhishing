import os
import sys
import json
import random

scanPhishingPath = os.path.dirname(os.path.abspath(__file__))[:-1*len(os.path.dirname(os.path.abspath(__file__)).replace("\\", "/").split("/")[-1])]
clearScreen = lambda: os.system('cls' if os.name == 'nt' else 'clear')

resetColouring = "\033[0m"
loadingAnimationArray = ["[□□□□□□□□□□]", "[■□□□□□□□□□]","[■■□□□□□□□□]", "[■■■□□□□□□□]", "[■■■■□□□□□□]", "[■■■■■□□□□□]", "[■■■■■■□□□□]", "[■■■■■■■□□□]", "[■■■■■■■■□□]", "[■■■■■■■■■□]", "[■■■■■■■■■■]"]
websitesConfig = json.loads(open(f"{scanPhishingPath}/config.sf").read())

def getRandomColour():
	while True:
		firstRandom = random.randint(0,1)
		secondRandom = random.randint(0,8)
		if firstRandom == 0 and (secondRandom == 4 or secondRandom == 0):
			#Remove Blue (\033[0;34m)
			#Remove Black (\033[0;30m)
			continue
		break
	# to found bad colours
	#getColour = f"\033[{firstRandom};3{secondRandom}m - \\033[{firstRandom};3{secondRandom}m " 
	getColour = f"\033[{firstRandom};3{secondRandom}m"
	return getColour


def writeToFile(fileName, writeData):
	file = open(fileName, mode="a")
	file.write(writeData + "\n")
	file.close()


def printUsingSys(toPrint):
	sys.stdout.write(toPrint)
	sys.stdout.flush()


def colourfulPrinting(toPrint):
	return f"{getRandomColour()}{toPrint}{resetColouring}"


import os
import shutil

path = os.path.expanduser("~/storage/shared")

def createFolder(name):

	folderName = os.path.join(path, name)
	if not os.path.exists(folderName):
		os.mkdir(name)
	elif os.path.isdir(name):
		print(f"{name} already exists.")
createFolder("Images")
createFolder("Apps")
createFolder("Downloads")
createFolder("Programming")
createFolder("Music")
def moveFile(file, folder):
	source = os.path.join(path, file)
	destination = os.path.join(path, folder)
	shutil.move(source, destination)


def checkFile():
	for File in os.listdir(path):
		if File.lower().endswith((".mp3",".mp4",".wav")):
			moveFile(File,"Music")
		else if File.lower().endswith((".jpeg", ".jpg", ".png", ".webp")):
			moveFile(File,"Images")
		else if File.lower().endswith((".py", ".cpp", ".js", ".c", ".cs")):
			moveFile(File,"Programming")
		else if File.lower().endswith((".exe",".apk")):
			moveFile(File, "Apps")
		else:
			moveFile(File, "Apps")
checkFile()

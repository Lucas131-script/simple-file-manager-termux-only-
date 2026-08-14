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
extensions = {
	".mp3": "Music",
	".mp4": "Music",
	".wav": "Music",
	".jpeg": "Images",
	".jpg": "Images",
	".png": "Images",
	".webp": "Images",
	".py": "Programming",
	".cpp": "Programming",
	".c": "Programming",
	".js": "Programming",
	".cs": "Programming",
	".exe": "Apps",
	".apk": "Downloads"
}
for file in os.listdir(path):
	if os.path.isfile(os.path.join(path, file)):
		name, extension = os.path.splitext(file)
		folder = extensions[get.extension]
		moveFile(file,folder)
		

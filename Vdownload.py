from sys import exit
import yt_dlp
import os
from colorama import init, Style, Fore
import pyfiglet
from time import sleep

init(autoreset=True)
TITLE = "Vdownload"


class Vdownload:
	def __init__(self):
		self.folder_name = "Downloads"
		self.first_launch = True
		self.url = None
		self.choice = None
		self.ydl_opts = {
			"outtmpl": os.path.join(self.folder_name, "%(title)s.%(ext)s"),
			"format": "best",
		}

	def greeting(self) -> None:
		return print(pyfiglet.figlet_format(TITLE, font="ansi_shadow"))

	def get_url(self) -> str:
		return input(Style.BRIGHT + Fore.BLUE + "Enter the URL of the video: ")

	def main(self) -> None:
		if self.first_launch:
			self.greeting()

		self.url = self.get_url()

		with yt_dlp.YoutubeDL(self.ydl_opts) as ydl:
			try:
				if not os.path.exists(self.folder_name):
					os.makedirs(self.folder_name, exist_ok=True)

				ydl.download([self.url])

				print(Style.BRIGHT + Fore.GREEN +
					  f"\n\nThe video was successfully saved to {os.path.abspath(self.folder_name)}")

				self.choice = input(Style.BRIGHT + Fore.GREEN +
									"Do you want to download another video? Y/N ").upper()

				if self.choice == "Y":
					self.first_launch = False
					self.main()

				elif self.choice == "N":
					print(Style.BRIGHT + Fore.GREEN +
						  "Goodbye! Don't forget to star my Github repository at this link: https://github.com/vesel4akProjects/Vdownload")
					sleep(4)
					exit(0)

				else:
					print(Style.BRIGHT + Fore.RED +
						  "An unavailable option. I'm leaving...")
					sleep(3)
					exit(0)

			except Exception as error:
				print(Style.BRIGHT + Fore.RED +
					  f"\n\nAn error occurred while downloading the video: {error}")
				sleep(3)
				exit(1)


if __name__ == "__main__":

	Vdownload().main()

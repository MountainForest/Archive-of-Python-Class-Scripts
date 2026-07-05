#CIS188_AlanLeon_Lab9_Files
#Author: Alan Leon & B.Griwzow
#Date:11/16/25
#This program uses the imported os ( eases intreraction with the operating system)
#and path (file path tasks) libraries
#to move PDF files into the directory PDF,
#.jpg image files into an images directory,
#and then prints the contents, number of files, and achieved goals.
#My program presumes the user pre-unzipped the files into their directory.
#Uses code from in class and the Cat Lab Sample.

import os
from pathlib import Path

def main():
    # Constants hodling the root, image and pdf path. 
    rootPath = 'files/' # make sure to unzip the files.zip
    imagePath = 'images/'
    pdfPath = 'pdf/'
    
    # Variabls storing images and pdf 
    imageCount = 0
    pdfCount = 0

    # Variables to hold path we moves the .jpgs and .pdfs respectively to.
    goalPathImg = rootPath + imagePath
    goalPathPdf = rootPath + pdfPath

    # Creates an image folder for images
    if not os.path.exists(goalPathImg):
        os.mkdir(goalPathImg)
        print('Successfully created the image folder.')
    if not os.path.exists(goalPathPdf):
        os.mkdir(goalPathPdf)
        print('Successfully created the pdf folder.')
    

    # this code will move any images of the
    # .jpg image type found in path's
    # subfolders to the new path
    for directory in os.listdir(rootPath):
        p = Path(rootPath + directory) # creates a new Path object, including
                                        # the path to search and each directory
        # now check for images and move them to the new path
        for image in p.glob('*.jpg'):
            imageCount += 1 # Adds 1 starting from the 0 of imageCount
            print(image.name)
            os.rename(image, goalPathImg + image.name)
          
        for pdf in p.glob('*.pdf'):
            pdfCount += 1 # Adds 1 starting from the 0 of pdfCount
            print(pdf.name)
            os.rename(pdf, goalPathPdf + pdf.name)


    # Outputs the root path and the directory they were moved to
    # The amount of .pdfs and .jpgs
    # The printed images and pdf folder file content.
    print('\nThe images in the ' + rootPath + ' directory were moved to '+ goalPathImg)
    print('\nThe images folder has the following files:\n')
    for imageFiles in os.listdir(goalPathImg):
        print(imageFiles)
    print('\nThe pdfs in the ' + rootPath + ' directory were moved to '+ goalPathPdf)
    print('\nThe pdf folder has the following files:\n')
    for pdfFiles in os.listdir(goalPathPdf):
        print(pdfFiles)
    print()
    print('There are', pdfCount, '.pdf files.')
    print('There are', imageCount, '.jpg files.')
    print('Program terminating...')
    

main()

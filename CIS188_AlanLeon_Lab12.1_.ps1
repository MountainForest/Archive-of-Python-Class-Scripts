#CIS188_AlanLeon_Lab12.1
# Author: Alan Leon 
# Date : 12//11/25
# Made using instructor provided code samples and powershell documentation examples 
# This program written in powershell's  scripting language
# moves pdfs into a driectory called pdf and images into an image directory.
# It effectively creates top level folders, and is a translation of my chapter 9 lab assignment.

# creates the pdf and image directories
$imageDir = New-Item -Path "C:\Users\joshu\Downloads\powershell\files\images" -ItemType Directory -Force
$pdfDir   = New-Item -Path "C:\Users\joshu\Downloads\powershell\files\pdfs" -ItemType Directory -Force


#get-childtitem moves the .jpg files              
$images = Get-ChildItem -Path "C:\Users\joshu\Downloads\powershell" -Force -Recurse -Include *.jpg

ForEach ($i in $images) {
    Move-Item $i.FullName -Destination $imageDir
}


# get-childitems moves the .pdf files
$pdfs = Get-ChildItem -Path "C:\Users\joshu\Downloads\powershell" -Force -Recurse -Include *.pdf

ForEach ($p in $pdfs) {
    Move-Item $p.FullName -Destination $pdfDir
}


# write-output writes out that the script action has been committed
Write-Output "All Images hve been moved :) :"
Get-ChildItem -Path $imageDir

Write-Output "All pdfs have been moved :) :"
Get-ChildItem -Path $pdfDir

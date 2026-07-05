#CIS188_AlanLeon_Lab12.2
# Author: Alan Leon
# Date: 12/11/25
# The following powershell the reads the employee.csv file and creates a
# a new file called phone.csv with the last name, first name, and phone
# number from employees.csv.
# The script is built from the instructor example, and MicroSoft documentation
# provided examples. 

# import-csv reads the file relative to the path
$file = Import-Csv -Path "C:\Users\joshu\Downloads\powershell\employees.csv"

# loops through the rows in the employees.csv
ForEach ($i in $file) {
    # creates phones.csv name and phone sections
    $user = $i.lname + "," + $i.fname + "," + $i.phone
    # adds in employees.csv columns into phones.csv 
    $user -join "`n" >> "C:\Users\joshu\Downloads\powershell\phone.csv"
}
# Output confirming creation of the new csv file
Write-Output "Success! You super user."

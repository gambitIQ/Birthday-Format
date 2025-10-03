
# Birthdate I/O Assignment by Zamambo Mkhize 


#Complete python Birthday I/O program designed to loop twice
def birthday():
    print(f'\nSample Output #{i}: ')
    print('\nPlease enter a birthday below')
    month       = input('\nMonth: ')
    date        = input('Date ')
    year        = input('Year ')
    week_day    = input('Do you know what day of the week that was? If not, then guess! ')
    print(f'\nIn Europe, that is:\n {week_day} {date} {month} {year}')

#Loop to allow second entry 
for i in range(1,3):
   birthday()
    
 

#Snapshot of Sample outputs
'''
Sample Output #1:

Please enter a birthday below 
Month: October
Date:  30
Year:  1986
Do you know what day of the week that was? If not, then guess! 
Tuesday

In Europe, that is:
Tuesday 30 October 1986
'''

'''Sample Output #2:

Please enter a birthday below 

Month: November
Date:  3
Year:  1989
Do you know what day of the week that was? If not, then guess! 
Friday

In Europe, that is:
Friday 3 November 1989
'''

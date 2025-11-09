def convert( amount, from_currency, to_currency):
    rates ={'USD':1, 'EUR':0.9, 'PKR':280}
    return amount / rates [from_currency]* rates[to_currency]

amount = float(input('Enter amount'))
from_curr = input('From currency (USD/EUR/PKR):').upper()
to_curr = input('To currency (USD/EUR/PKR )').upper()
print('Converted amount:',convert(amount,from_curr,to_curr))
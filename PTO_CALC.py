from datetime import date, timedelta
import pandas as pd

accrual = 2.31
starting_balance = 100.85

today = date.today()
target_date = date(2026,12,31)
# sick_days = ['date':{date(2026,5,10), 'hours': 4}]

vacations = [{'date': date(2026,6,19),'hours': 40},
    {"date": date(2026, 9, 1), "hours": 32}]


def get_pto_hours(accrual, today, target_date, starting_balance, vacations):
    current_date = today
    balance = starting_balance
    while current_date <= target_date:
        for vacation in vacations:
            if vacation['date'] == current_date:
                balance -= vacation['hours']
        if current_date.weekday() == 4:
            balance +=  accrual
            if balance > 120:
                balance = 120             
        current_date += timedelta(days = 1)   
           
    return balance

total = get_pto_hours(accrual, today, target_date,starting_balance,vacations)

for vacation in vacations:
    print('We have vacation on', vacation['date'], 'and will use', vacation['hours'], 'hours')

print(f'Total balance on {target_date} is {total:.2f} ')
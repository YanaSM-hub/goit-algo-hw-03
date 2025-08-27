from datetime import datetime
def get_days_from_today(date:str)->int:
    try:
        #перетворюємо рядок в дату
        given_date = datetime.strptime(date, "%Y-%m-%d").date()
        #виводимо поточну дату
        today = datetime.today().date()
        #рахуємо різницю
        delta = today - given_date
        return delta.days
    except ValueError:
        raise ValueError("Невірний формат дати! Використовуйте формат 'YYYY-MM-DD'.")
print(get_days_from_today("2022-02-24")) 

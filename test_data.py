import bot

def test_newer_data_year():
    # Тестируем функцию is_date_earlier с более ранней датой
    assert bot.is_date_earlier("2026-08-19") == True

def test_newer_data_month():
    # Тестируем функцию is_date_earlier с более ранней датой
    assert bot.is_date_earlier("2027-07-19") == True

def test_newer_data_day():
    # Тестируем функцию is_date_earlier с более ранней датой
    assert bot.is_date_earlier("2027-08-18") == True


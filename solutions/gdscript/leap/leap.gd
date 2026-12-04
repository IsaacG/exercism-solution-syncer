func leap(year):
    if year % 4 == 0 and (year % 400 == 0 or year % 100 != 0):
		return true
	return false
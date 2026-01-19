def calculate_pay(hours, rate):
    return hours * rate

def employee_statistics(hours_list):
    return max(hours_list), min(hours_list), sum(hours_list)/len(hours_list)

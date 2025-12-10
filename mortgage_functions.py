def loan_amount_cal(principal, down_payment) -> float:
    return principal - down_payment


def monthly_interest_rate(annual_rate) -> float:
    return annual_rate / 100 / 12


def number_of_payment(years) -> int:
    return years * 12


def loan_to_value_calc(principal, down_payment) -> float:
    loan_amount = loan_amount_cal(principal, down_payment)
    return loan_amount / principal * 100


def is_pmi_needed(loan_to_value) -> bool:
    return loan_to_value > 80

def find_down_payment_rate(principal, down_payment) -> float:
    return down_payment / principal  * 100


def mortgage_calc(principal, down_payment, annual_rate, years) -> tuple:
    loan = loan_amount_cal(principal, down_payment)
    rate = monthly_interest_rate(annual_rate)
    n = number_of_payment(years)

    monthly_payment = loan * rate / (1 - (1 + rate) ** (-n))
    total_payment_paid = monthly_payment * n
    total_interest_paid = total_payment_paid - loan
    loan_to_value = loan_to_value_calc(principal, down_payment)
    down_payment_rate = find_down_payment_rate(principal, down_payment)

    return monthly_payment, total_payment_paid, total_interest_paid, loan_to_value, down_payment_rate

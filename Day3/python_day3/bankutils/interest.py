def simple_interest(principal,rate,years):

    """simple intrest calculate"""
    return (principal*rate*years)/100


def compound_interest(principal, rate, years, times_per_year=1):
    """Calculate compound interest."""

    amount = principal * (
        1 + rate / (100 * times_per_year)
    ) ** (times_per_year * years)

    return amount - principal

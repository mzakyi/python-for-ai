def calculate_total_sales(quantity, price):
    #'''Calculate total sales given quantity and price per item.'''
    return quantity * price

def format_currency(amount):
    """Format the amount as a currency."""
    return "${:,.2f}".format(amount)




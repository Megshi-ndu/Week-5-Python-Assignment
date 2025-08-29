class smartphone:
    def __init__(self):
        self.__maxprice = 50000  # private variable

    def sell(self):
        if self.__maxprice < 60000:
            # If price is below 60000, apply discount
            discount_price = self.__maxprice * 0.9  # 10% discount
            print("Discounted Price: {}".format(discount_price))
        else:
            print("Selling Price: {}".format(self.__maxprice))

    def set_price(self, price):
        self.__maxprice = price

# Usage
Phone = smartphone()
Phone.sell()  # Output: Discounted Price: 45000.0

Phone.set_price(65000)
Phone.sell()  # Output: Selling Price: 65000
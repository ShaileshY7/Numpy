prices=[100,200,300]

final_prices=[]
discount=10
for price in prices:

    final_price=price-(price*(discount/100))
    final_prices.append(final_price)
print(final_prices)
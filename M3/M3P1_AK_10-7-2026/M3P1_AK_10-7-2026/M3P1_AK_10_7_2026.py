
# M3P1 Stock

print("Hello world")  # Start test

#Input
stock_ticker = input("Enter stock ticker: ")
numb_shares = float(input("Enter number of shares: "))
cost_per_share = float(input("Enter cost per share: $"))

#Process
invested = numb_shares * cost_per_share

#Output
print()
print(stock_ticker, f"${invested:.2f}")

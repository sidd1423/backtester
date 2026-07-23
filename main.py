import json
import matplotlib.pyplot as plt

BUY_VALUE = 250
SELL_VALUE = 300
CASH = 100000
MAX_BUY = 1

cash = CASH
shares = 0
portfolio_value = cash
x = []
y = []


def strategy1(h, l, s, c, d):
    if h > SELL_VALUE and s > 0:
        c += s * h
        print(f"{d} SELL {s} @ {h}")
        s = 0
    elif BUY_VALUE > l:
        buy = c // l
        c -= buy * l

        if buy > 0:
            s += buy
        else:
            return [s, c]

        print(f"{d} BUY {buy} @ {l}")

    return [s, c]


def strategy2(h, l, s, c, d):
    if h > SELL_VALUE and s > 0:
        c += s * h
        print(f"{d} SELL {s} @ {h}")
        s = 0
    elif l < BUY_VALUE:
        buy = c // l

        if buy > MAX_BUY:
            buy = MAX_BUY

        c -= buy * l

        if buy > 0:
            s += buy
        else:
            return [s, c]

        print(f"{d} BUY {buy} @ {l}")

    return [s, c]


with open("AAPL.json", "r", encoding="utf-8") as aapl:
    data = json.load(aapl)

for key, value in reversed(data.items()):
    decision = strategy1(float(value["high"]), float(value["low"]), shares, cash, key)
    shares = decision[0]
    cash = decision[1]
    portfolio_value = cash + shares * float(value["close"])
    x.append(key[5:])
    y.append(portfolio_value)


print(f"FINAL PORTFOLIO VALUE: ${portfolio_value}")
print(f"GROWTH: {round((portfolio_value / CASH * 100) - 100, 3)}%")

custom_labels = [label if i % 10 == 0 else "" for i, label in enumerate(x)]

plt.plot(x, y)
plt.xticks(range(len(x)), custom_labels)
plt.title("Portfolio Value")
plt.show()

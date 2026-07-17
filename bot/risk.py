from bot.config import STOP_LOSS_PERCENT, TAKE_PROFIT_PERCENT


def calculate_stop_loss(entry_price, side):
    if side == "BUY":
        return round(entry_price * (1 - STOP_LOSS_PERCENT / 100), 2)
    else:
        return round(entry_price * (1 + STOP_LOSS_PERCENT / 100), 2)


def calculate_take_profit(entry_price, side):
    if side == "BUY":
        return round(entry_price * (1 + TAKE_PROFIT_PERCENT / 100), 2)
    else:
        return round(entry_price * (1 - TAKE_PROFIT_PERCENT / 100), 2)
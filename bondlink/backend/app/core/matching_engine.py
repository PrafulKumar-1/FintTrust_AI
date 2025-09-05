import heapq
from collections import defaultdict
import time
from typing import List, Dict, Any

# In a real application, the 'order' object would be the SQLAlchemy model
# For simplicity in this standalone module, we'll treat it like a dict/object
# with attributes like 'side', 'quantity', 'price', 'bond_isin'.

class MatchingEngine:
    def __init__(self):
        # {isin: [(-price, timestamp, order)]} - using negative price for max-heap
        self.buy_orders: Dict[str, List] = defaultdict(list)
        # {isin: [(price, timestamp, order)]} - min-heap
        self.sell_orders: Dict[str, List] = defaultdict(list)

    def process_order(self, order: Any) -> List:
        """
        Processes an incoming order and returns a list of trades executed.
        """
        trades =[]
        if order.side == "BUY":
            trades = self._match_buy_order(order)
        else: # SELL
            trades = self._match_sell_order(order)

        # If the order is not fully filled, add the remainder to the book
        if order.quantity > 0:
            self._add_order_to_book(order)
        else:
            # In a real system, update order status to "FILLED" in the DB
            order.status = "FILLED"

        return trades

    def _match_buy_order(self, buy_order: Any) -> List:
        trades =[]
        sell_book = self.sell_orders[buy_order.bond_isin]

        # Match while the buy order has quantity and there are sell orders
        # that meet the price (sell_price <= buy_price)
        while sell_book and buy_order.quantity > 0 and buy_order.price >= sell_book:
            sell_price, _, sell_order = sell_book # Peek at the best sell order

            trade_quantity = min(buy_order.quantity, sell_order.quantity)

            trades.append({
                "price": sell_price,
                "quantity": trade_quantity,
                "buy_order_id": buy_order.id,
                "sell_order_id": sell_order.id
            })

            buy_order.quantity -= trade_quantity
            sell_order.quantity -= trade_quantity

            if sell_order.quantity == 0:
                heapq.heappop(sell_book) # Remove filled order from book
                # In a real system, update sell_order status to "FILLED"
                sell_order.status = "FILLED"

        return trades

    def _match_sell_order(self, sell_order: Any) -> List:
        trades =[]
        buy_book = self.buy_orders[sell_order.bond_isin]

        # Match while sell order has quantity and there are buy orders
        # that meet the price (buy_price >= sell_price). Note: buy_price is negative in heap.
        while buy_book and sell_order.quantity > 0 and -buy_book >= sell_order.price:
            buy_price_neg, _, buy_order = buy_book # Peek
            buy_price = -buy_price_neg

            trade_quantity = min(sell_order.quantity, buy_order.quantity)

            trades.append({
                "price": buy_price,
                "quantity": trade_quantity,
                "buy_order_id": buy_order.id,
                "sell_order_id": sell_order.id
            })

            sell_order.quantity -= trade_quantity
            buy_order.quantity -= trade_quantity

            if buy_order.quantity == 0:
                heapq.heappop(buy_book) # Remove filled order
                # In a real system, update buy_order status to "FILLED"
                buy_order.status = "FILLED"

        return trades

    def _add_order_to_book(self, order: Any):
        """
        Adds a partially filled or new order to the order book.
        """
        timestamp = time.time()
        # In a real system, update order status to "PARTIALLY_FILLED" or "OPEN"
        if order.status!= "PARTIALLY_FILLED":
             order.status = "OPEN"

        if order.side == "BUY":
            heapq.heappush(
                self.buy_orders[order.bond_isin],
                (-order.price, timestamp, order)
            )
        else: # SELL
            heapq.heappush(
                self.sell_orders[order.bond_isin],
                (order.price, timestamp, order)
            )

# Create a singleton instance to be used across the application
matching_engine = MatchingEngine()
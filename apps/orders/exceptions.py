class OrderError(Exception):
    pass


class EmptyCartError(OrderError):
    pass


class InsufficientBalanceError(OrderError):
    pass


class InsufficientStockError(OrderError):
    pass

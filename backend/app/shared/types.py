from decimal import Decimal
from typing import Annotated

from pydantic import PlainSerializer

# Application-layer money and quantity types — never use float for these domains.
Money = Annotated[
    Decimal,
    PlainSerializer(lambda v: format(v, "f"), return_type=str),
]
Quantity = Annotated[
    Decimal,
    PlainSerializer(lambda v: format(v, "f"), return_type=str),
]

MONEY_PRECISION = Decimal("0.0001")  # NUMERIC(19,4)
QUANTITY_PRECISION = Decimal("0.000001")  # NUMERIC(19,6)

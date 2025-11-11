from __future__ import annotations
from pathlib import Path
from typing import cast

import pandas as pd
import pandera as pa
from pandera.typing import DataFrame, Series


class OutputSchema(pa.DataFrameModel):
    """Schema for retail products dataset."""

    InvoiceNo: Series[str]
    StockCode: Series[str] = pa.Field(nullable=True)
    Description: Series[str] = pa.Field(nullable=True)
    Quantity: Series[int] = pa.Field(ge=1)
    InvoiceDate: Series[str]
    UnitPrice: Series[float]
    CustomerID: Series[float] = pa.Field(nullable=True)
    Country: Series[str]


@pa.check_types(lazy=True)
def retrieve_retail_products(path: Path) -> DataFrame[OutputSchema]:
    return cast(DataFrame[OutputSchema], pd.read_csv(path))


def main() -> None:
    try:
        products = retrieve_retail_products(Path("datasets/online_retail.csv"))
        print(products.head())
    except pa.errors.SchemaErrors as err:
        print(err)


if __name__ == "__main__":
    main()

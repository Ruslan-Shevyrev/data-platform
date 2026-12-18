import pandas as pd
from data_platform.pipelines.orders.transform import transform_orders

def test_transform():
    row = dict(order_id=1, quantity=2, unit_price=10, order_date='2026-12-18T10:00:00Z')
    result = transform_orders(pd.DataFrame([row, row, dict(row, order_id=2, quantity=-1)]))
    assert len(result) == 1
    assert result.iloc[0]['total_amount'] == 20

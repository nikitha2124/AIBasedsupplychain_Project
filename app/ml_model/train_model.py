import pandas as pd
from sklearn.linear_model import LinearRegression  # FIXED: lowercase "linear_model"
import joblib
from app.database import sales_collection

def train_model():
    data = list(sales_collection.find({}, {'_id': 0}))  # FIXED: Corrected dict syntax
    df = pd.DataFrame(data)

    df['date'] = pd.to_datetime(df['date'])
    df['day'] = df['date'].dt.dayofweek

    # FIXED: Use double brackets to select multiple columns
    X = df[['day', 'market_trend_index', 'price']]
    y = df['units_sold']  # FIXED: Use single brackets for one column

    model = LinearRegression()
    model.fit(X, y)
    joblib.dump(model, "app/ml_model/demand_model.pkl")
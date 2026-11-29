import pandas as pd
import joblib
from surprise import Dataset, Reader, SVD
from surprise.model_selection import cross_validate

def train_recommendation_model(data_path: str = "s3://shopfast-datalake/interactions.csv"):
    df = pd.read_csv(data_path)
    reader = Reader(rating_scale=(1, 5))
    data = Dataset.load_from_df(df[["user_id", "product_id", "interaction_weight"]], reader)

    model = SVD(n_factors=50, n_epochs=20, lr_all=0.005, reg_all=0.02, random_state=42)
    cross_validate(model, data, measures=["RMSE", "MAE"], cv=5, verbose=True)

    trainset = data.build_full_trainset()
    model.fit(trainset)
    joblib.dump(model, "model_svd_v3.pkl")
    print("Modelo SVD entrenado y serializado exitosamente.")

if __name__ == "__main__":
    train_recommendation_model()

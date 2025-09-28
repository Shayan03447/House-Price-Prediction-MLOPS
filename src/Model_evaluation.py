import logging
import os
import joblib
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import pandas as pd
import numpy as np
import json
log_dir="log"
os.makedirs(log_dir, exist_ok=True)

logger=logging.getLogger("Data_preprocessing.py")
logger.setLevel("DEBUG")

console_handlar=logging.StreamHandler()
console_handlar.setLevel("DEBUG")

log_file_path=os.path.join(log_dir, "Data_preprocessing.py")
file_handler=logging.FileHandler(log_file_path)
file_handler.setLevel("DEBUG")

formatter=logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
console_handlar.setFormatter(formatter)
file_handler.setFormatter(formatter)

logger.addHandler(console_handlar)
logger.addHandler(file_handler)

def load_test_data(data_path: str):
    "Load preprocessed test data"
    try:
        test_df= pd.read_csv(os.path.join(data_path, "test.csv"))
        
        X_test=test_df.drop("target", axis=1)
        y_test =test_df["target"]
        logger.info(f"Loaded test data from: {data_path}")
        return X_test, y_test
    except Exception as e:
        logger.error("Error occured while loading the data: %s", e)
        raise

def load_model(model_path="Artifacts/Models", file_name="best_model.pkl"):
    "Load trained model"
    try:
        file_path=os.path.join(model_path, file_name)
        model=joblib.load(file_path)
        logger.debug(f"Model loaded from: {file_path}")
        return model
    except Exception as e:
        logger.error("Error while loading model: %s", e)
        raise

def evaluate_model(model, X_test, y_test):
    "Evaluate model performance"
    try:
        y_pred=model.predict(X_test)

        r2=r2_score(y_test, y_pred)
        mse=mean_squared_error(y_test, y_pred)
        rmse=np.sqrt(mse)
        mae=mean_absolute_error(y_test, y_pred)
        logger.info(f"R2 Score: {r2: .4f}")
        logger.info(f"mse: {mse: .4f}")
        logger.info(f"RMSE: {rmse: .4f}")
        metrics_dict={
            "r2":r2,
            "mse":mse,
            "mae":mae,
            "rmse":rmse
        }
        logger.debug("Model evaluation metrics calculated")

        return metrics_dict
    except Exception as e:
        logger.error("Error while evaluating the model %s", e)
        raise

def save_metrics(metrics: dict, file_path: str) -> None:
    "Save the evaluation metrics to a json file"
    try:
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, "w") as file:
            json.dump(metrics, file , indent=4)
        logger.debug("Metrics saved to: %s", file_path)
    except Exception as e:
        logger.error("Error occured while saving the metrics: %s", e)
        raise




def main():
    try:
        data_path="Artifacts/Preprocesses"
        model_path="Artifacts/Models"
        X_test, y_test=load_test_data(data_path)
        model=load_model(model_path)
        metrics=evaluate_model(model, X_test, y_test)
        save_metrics(metrics, "reports/metrics.json")
        logger.info(f"Evaluation Metrics: {metrics}")
    except Exception as e:
        logger.error("Evaluation_pipeline failed: %s", e)
        print(f"Error {e}")
if __name__ == "__main__":
    main()





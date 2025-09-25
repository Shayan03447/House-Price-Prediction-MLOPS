import logging
import os
import pandas as pd
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.model_selection import GridSearchCV
import joblib

log_dir="log"
os.makedirs(log_dir, exist_ok=True)

logger=logging.getLogger("Model_training.py")
logger.setLevel("DEBUG")

console_handlar=logging.StreamHandler()
console_handlar.setLevel("DEBUG")

log_file_path=os.path.join(log_dir, "Model_training.py")
file_handler=logging.FileHandler(log_file_path)
file_handler.setLevel("DEBUG")

formatter=logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
console_handlar.setFormatter(formatter)
file_handler.setFormatter(formatter)

logger.addHandler(console_handlar)
logger.addHandler(file_handler)

def load_preprocess_data(path: str):
    try:
        train_df=pd.read_csv(os.path.join(path, "train.csv"))
        test_df=pd.read_csv(os.path.join(path,"test.csv"))

        X_train=train_df.drop("target", axis=1)
        y_train=train_df["target"]
        X_test=test_df.drop("target", axis=1)
        y_test=test_df["target"]

        logger.info(f"Loaded preprocessed data from {path}")
        return X_train, y_train, X_test, y_test
    except Exception as e:
        logger.error("Error while loading preprocessed data: %s", e)
        raise

def train_model(model, param_grid, X_train, y_train):
    try:
        grid= GridSearchCV(model, param_grid, cv=5, scoring="r2", n_jobs=-1)
        grid.fit(X_train, y_train)
        
        logger.info(f"Best Params for {model.__class__.__name__}: {grid.best_params_}")
        logger.info(f"Best Score for {model.__class__.__name__}: {grid.best_score_:.4f}")
        return grid.best_estimator_, grid.best_params_, grid.best_score_
    except Exception as e:
        logger.error("Error in train_model: %s", e)
        raise

def compare_model(X_train,y_train):
    try:
        model_params={
            "RandomForest": (
                RandomForestRegressor(random_state=42),
                {
                    "n_estimators":[100,200],
                    "max_depth":[None, 10],
                    "max_features":["sqrt","log2"]
                }
            ),
            "GradientBoosting":(
                GradientBoostingRegressor(random_state=42),
                {
                    "n_estimators":[100,200],
                    "learning_rate":[0.05, 0.1],
                    "max_depth":[3, 5]
                }
            )
        }
        best_model=None
        best_score=-float("inf")
        best_params=None

        for model_name, (model, param_grid) in model_params.items():
            logger.info(f"Training {model_name}...")
            tuned_model, params, score = train_model(model, param_grid, X_train, y_train)
            if score > best_score:
                best_model=tuned_model
                best_score = score
                best_params = params
        return best_model, best_params, best_score
    except Exception as e:
        logger.error("Error in compare_model: %s", e)
        raise

def save_model(model, save_path="Artifacts/Models", file_name="best_model.pkl"):
    try:
        os.makedirs(save_path, exist_ok=True)
        file_path=os.path.join(save_path, file_name)
        joblib.dump(model, file_path)
        logger.info(f"Model saved successfully at {file_path}")
    except Exception as e:
        logger.error(f"Error while saving the model: {e}")
        raise

def main():
    data_path="Artifacts/Preprocesses"
    X_train, y_train, X_test, y_test=load_preprocess_data(data_path)
    logger.info("Starting model comperison...")
    best_model, best_params, best_score= compare_model(X_train,y_train)

    
    logger.info(f"Best Model: {best_model.__class__.__name__}")
    logger.info(f"Best Params: {best_params}")
    logger.info(f"Best Score: {best_score:.4f}")
    save_model(best_model)

if __name__=="__main__":
    main()




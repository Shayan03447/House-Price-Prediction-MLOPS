import logging
import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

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

def load_ingested_data(path: str)-> pd.DataFrame:
    try:
        df=pd.read_csv(path)
        logger.debug("Ingested data loaded from: {path}")
        return df
    except Exception as e:
        logger.error("Unexpected error while loading the injested data: %s", e)
        raise

def preprocess_data(df: pd.DataFrame):
    try:
        # Missing values
        null=df.isnull().sum()
        logger.debug(f"Total missing values in the DataFrame: \n{null}")
        # Explore the ocean_proximity
        ocean_values=df["ocean_proximity"].value_counts()
        logger.debug(f"Values counts for ocean_proximity:\n{ocean_values}")
        # Convert numerical columns to float64, coercing errors to NAN
        numerical_columns=['longitude', 'latitude', 'housing_median_age', 'total_rooms', 
                  'total_bedrooms', 'population', 'households', 'median_income', 
                  'median_house_value']
        for col in numerical_columns:
            df[col]=pd.to_numeric(df[col], errors="coerce") 
        # Fill missing values in total_bedrooms
        total_bedrooms_median=df["total_bedrooms"].median()
        df["total_bedrooms"]=df["total_bedrooms"].fillna(total_bedrooms_median)
        logger.debug(f"Missing values in total_bedrooms filled with total median: {total_bedrooms_median}")
        # Drop rows with missing critical values
        df=df.dropna(subset=['median_house_value','median_income','housing_median_age'])
        df=df.drop_duplicates()
        logger.debug("Duplicates rows dropped successfully")
        # Enocde categorical column "ocean_proximity"
        df_encoded=pd.get_dummies(df, columns=['ocean_proximity'], drop_first=True)
        logger.debug("Applied one-hot encoding on ocean_proximity")
        # Features/target split
        X=df_encoded.drop(["median_house_value", "longitude", "latitude", "total_rooms", "households"], axis=1)
        logger.debug(f"X in Dataframe: {X}")
        y=df_encoded["median_house_value"]
        logger.debug(f"y in Dataframe: {y}")
        feature_names=X.columns.to_list()
        # Train-Test-Split
        X_train, X_test, y_train, y_test= train_test_split(X, y, test_size=0.2, random_state=42)
        logger.debug("Performed train_test split")
        # Scale Features
        scaler=StandardScaler()
        X_train_scaled=scaler.fit_transform(X_train)
        X_test_scaled=scaler.transform(X_test)
        logger.debug("Preprocessing complete")
        return X_train_scaled, y_train, X_test_scaled, y_test, feature_names
    except Exception as e:
        logger.error("Error during preprocessing: %s", e)
        raise

def save_preprocessed_data(X_train, y_train, X_test, y_test, feature_names, save_path: str):
    try:
        os.makedirs(save_path, exist_ok=True)
        # Trining Dataframe
        # Convert arrays back to DataFrame with correct column names
        train_df=pd.DataFrame(X_train, columns=feature_names)
        train_df["target"]=y_train.values
        logger.debug(f"Training DataFrame Build Successfully: {train_df}")
        # Test Dataframe
        test_df=pd.DataFrame(X_test, columns=feature_names)
        test_df["target"]=y_test.values
        logger.debug(f"Testing DataFrame Build Successfully: {test_df}")
        train_df.to_csv(os.path.join(save_path, "train.csv"), index=False)
        test_df.to_csv(os.path.join(save_path, "test.csv"), index=False)
        logger.debug(f"Preprocessed data saved at {save_path}")
    except Exception as e:
        logger.error("Error while saving preprocessed data :%s", e)
        raise

def main():
    try:
        df=load_ingested_data("Artifacts/ingested_data.csv")
        X_train_scaled, y_train, X_test_scaled, y_test, feature_names = preprocess_data(df)
        save_preprocessed_data(X_train_scaled, y_train, X_test_scaled, y_test, feature_names, save_path="Artifacts/Preprocesses")
        logger.info("Preprocessed pipeline complete: %s")
    except Exception as e:
        logger.error("Preprocessing pipeline failed: %s", e)
        print(f"Error: {e}")

if __name__ =="__main__":
    main()








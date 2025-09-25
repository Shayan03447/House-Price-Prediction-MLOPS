import logging 
import os
import pandas as pd

log_dir="log"
os.makedirs(log_dir, exist_ok=True)

logger=logging.getLogger("Data_ingestion.py")
logger.setLevel("DEBUG")

console_handlar=logging.StreamHandler()
console_handlar.setLevel("DEBUG")

log_file_path=os.path.join(log_dir, "Data_ingestion.py")
file_handlar=logging.FileHandler(log_file_path)
file_handlar.setLevel("DEBUG")

formatter=logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
console_handlar.setFormatter(formatter)
file_handlar.setFormatter(formatter)

logger.addHandler(console_handlar)
logger.addHandler(file_handlar)

def load_data() -> pd.DataFrame:
    try:
        df=pd.read_csv("data/housing.csv")
        logger.debug("Housing Data Loaded Successfully")
        return df
    except Exception as e:
        logger.error("Unexpected error while loading the data: %s", e)
        raise

def save_data(df: pd.DataFrame, save_path:str) -> str:
    try:
        os.makedirs(os.path.dirname(save_path),exist_ok=True)
        df.to_csv(save_path, index=False)
        logger.debug(f"Data saved successfully at { save_path}")
        return save_path
    except Exception as e:
        logger.error("Unexpected error while saving the data: %s",e)
        raise
def main():
    try:
        df=load_data()
        save_path="Artifacts/ingested_data.csv"
        save_data(df, save_path)
        logger.info("Data_ingestion pipeline completed")
    except Exception as e:
        logger.error("Ingestion pipeline failed: %e", e)
        print(f"Error: {e}")

if __name__ =="__main__":
    main()


    


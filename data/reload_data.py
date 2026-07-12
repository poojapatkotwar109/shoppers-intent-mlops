 # This file loads CSV data into MySQL with correct TRUE/FALSE conversion

import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv
import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from utils.logger import get_logger

load_dotenv()

logger = get_logger(__name__)


def get_engine():
    try:
        url = (
            f"mysql+pymysql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}"
            f"@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"
        )

        engine = create_engine(url)

        logger.info("MySQL engine created successfully")

        return engine

    except Exception as e:
        logger.error(f"Failed to create MySQL engine: {e}")
        raise


def reload():
    try:
        engine = get_engine()

        # Correct CSV file name
        df = pd.read_csv("data/online_shoppers_intention (1).csv")

        logger.info(f"CSV loaded — {len(df)} rows")

        # Convert boolean columns
        df['Weekend'] = (
            df['Weekend']
            .astype(str)
            .str.strip()
            .str.upper()
            .map({'TRUE': 1, 'FALSE': 0})
        )

        df['Revenue'] = (
            df['Revenue']
            .astype(str)
            .str.strip()
            .str.upper()
            .map({'TRUE': 1, 'FALSE': 0})
        )

        logger.info("Weekend and Revenue converted successfully")

        # Load data into MySQL
        df.to_sql(
            'online_shoppers',
            engine,
            if_exists='replace',
            index=False
        )

        logger.info(f"Loaded {len(df)} rows into MySQL")

        logger.info(
            f"Revenue distribution:\n{df['Revenue'].value_counts()}"
        )

    except Exception as e:
        logger.error(f"Data reload failed: {e}")
        raise


if __name__ == "__main__":
    reload()
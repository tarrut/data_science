import pandera.pandas as pa
import pandas as pd

from utils.logger import get_logger


schema = pa.DataFrameSchema(
    columns = {
        "ADDRESSID": pa.Column(str, nullable=False),
        "CITY": pa.Column(str),
        "POSTALCODE": pa.Column(str),
        "STREET": pa.Column(str),
        "BUILDING": pa.Column(str, nullable=True),
        "COUNTRY": pa.Column(str),
        "REGION": pa.Column(str),
        "ADDRESSTYPE": pa.Column(str),
        "LATITUDE": pa.Column(float, checks=pa.Check.between(-90, 90)),
        "LONGITUDE": pa.Column(float, checks=pa.Check.between(-180, 180)),
    },
    checks = pa.Check(lambda df: df["LATITUDE"].notnull() == df["LONGITUDE"].notnull(), error="Latitude and longitude must appear together."),
    coerce = True
)

def run_clean_data() -> pd.DataFrame:

    logger = get_logger(__name__)
    
    addresses = pd.read_csv("data/Addresses.csv")
    logger.info("Addresses df has been read")

    addresses = schema.validate(addresses)
    logger.info("Addresses df has been validated")
    
    return addresses


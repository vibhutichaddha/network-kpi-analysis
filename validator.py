import pandas as pd
class KPIValidator:
    def __init__(self,data):
        self.data=data
        self.required_columns=["Cell_ID",
                           "Site_ID",
                           "Hour",
                           "RSRP",
                           "SINR",
                           "Latency",
                           "Throughput",
                           "Packet_Loss",
                           "Connected_Users",
                           "Network_Status"]
        self.numeric_columns=["RSRP",
                          "SINR",
                          "Latency",
                          "Throughput",
                          "Packet_Loss",
                          "Connected_Users"]
    def validate_columns(self):
        missing_columns=[]
        for columns in self.required_columns:
            if columns not in self.data.columns:
                missing_columns.append(columns)
        if missing_columns:
            print("Missing Columns:",missing_columns)
            return False
        return True
    def validate_missing_values(self):
        if self.data.isnull().values.any():
            print("Dataset containing missing values")
            return False
        return True
    def validate_duplicates(self):
        duplicates=self.data.duplicated(subset=["Cell_ID","Hour"])
        if duplicates.any():
            print("Duplicate Cell ID and Hour found")
            return False
        return True
    def validate_numeric_columns(self):
        for column in self.numeric_columns:
            if not pd.api.types.is_numeric_dtype(self.data[column]):
                print(f"{column}must contain numeric value")
                return False
        return True
    def validate_kpi_ranges(self):
        if (self.data["Latency"]<0).any():
            print("Latency cannot be negative")
            return False
        if (self.data["Throughput"]<0).any():
            print("Throughput cannot be negative")
            return False
        if (self.data["Packet_Loss"]<0).any():
            print("Packet_Loss cannot be negative")
            return False
        if (self.data["Connected_Users"]<0).any():
            print("Connected_Users cannot be negative")
            return False
        return True
    def validate(self):
        if not self.validate_columns():
            print("COLUMN VALIDATION FAILED")
            return False
        if not self.validate_missing_values():
            print("Missing value validation failed")
            return False
        if not self.validate_duplicates():
            print("Duplicate validation field")
            return False
        if not self.validate_kpi_ranges():
            print("KPI range validation failed")
            return False
        if not self.validate_numeric_columns():
            print("Numeric column validation failed")
            return False
        print("Dataset validation successful")
        return True 
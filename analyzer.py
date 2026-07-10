import numpy as np
from decorator import execution_time, log_function 
class KPIAnalyzer:
    def __init__(self,data):
        self.data=data
    @execution_time
    @log_function
    def average_rsrp_per_site(self):
        return self.data.groupby("Site_ID")["RSRP"].mean()
    @execution_time
    @log_function
    def average_latency(self):
        return self.data["Latency"].mean()
    def calculate_severity_score(self):
        self.data["Severity_Score"]=0
        self.data.loc[self.data["RSRP"]<-100,"Severity_Score"]+=1
        self.data.loc[self.data["SINR"]<10,"Severity_Score"]+=1
        self.data.loc[self.data["Latency"]>50,"Severity_Score"]+=1
        self.data.loc[self.data["Throughput"]<50,"Severity_Score"]+=1
        self.data.loc[self.data["Packet_Loss"]>2,"Severity_Score"]+=1
    @execution_time
    @log_function
    def get_worst_cells(self):
        self.calculate_severity_score()
        worst_cells=self.data.sort_values(by="Severity_Score",ascending=False)
        return worst_cells.head(10)
    @execution_time
    @log_function
    def get_peak_traffic_hour(self):
        hourly_traffic=self.data.groupby("Hour")["Connected_Users"].sum()
        return hourly_traffic.idxmax()
    def calculate_kpi_statistics(self):
        kpi_columns = [
            "RSRP",
            "SINR",
            "Latency",
            "Throughput"]
        statistics={}
        for column in kpi_columns:
            values=self.data[column].to_numpy()
            statistics[column]={"Mean":np.mean(values),
                                "Median":np.median(values),
                                "Variance":np.variance(values),
                                "Standard Deviation":np.std(values)}
        return statistics
    def yield_bad_kpis(self):
        for _,cell in self.data.iterrows():
            bad_kpis=[]
            if cell["RSRP"]<-100:
                bad_kpis.append("Poor RSRP")
            if cell["SINR"]<10:
                bad_kpis.append("Low SINR")
            if cell["Latency"]>50:
                bad_kpis.append("High Latency")
            if cell["Throughput"]<50:
                bad_kpis.append("Low Throughput")
            if cell["Packet_Loss"]>2:
                bad_kpis.append("High Packet Loss")
            if bad_kpis:
                yield {
                    "Cell_ID":cell["Cell_ID"],
                    "Site_ID":cell["Site_ID"],
                    "Bad_KPIs":bad_kpis}
    @execution_time
    @log_function
    def calculate_kpi_statistics(self):
        kpi_columns=["RSRP","SINR","Latency","Throughput"]
        statistics={}
        for column in kpi_columns:
            values=self.data[column].to_numpy()
            statistics[column]={"Mean":np.mean(values),
                                "Median":np.median(values),
                                "Variance":np.var(values),
                                "Standard Deviation":np.std(values)}
        return statistics
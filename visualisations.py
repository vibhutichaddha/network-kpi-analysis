import matplotlib.pyplot as plt
import seaborn as sns
class KPIVisualizer:
    def __init__(self,data):
        self.data=data
    def throughput_trend(self):
        throughput_data=self.data.groupby("Hour")["Throughput"].mean()
        plt.figure(figsize=(8,5))
        plt.plot(throughput_data.index,throughput_data.values,marker="o")
        plt.title("Throughput Trend")
        plt.xlabel("Hour")
        plt.ylabel("Average Throughput")
        plt.grid()
        plt.show()
    def latency_trend(self):
        latency_data=self.data.groupby("Hour")["Latency"].mean()
        plt.figure(figsize=(8,5))
        plt.plot(latency_data.index,latency_data.values,marker="o")
        plt.title("Latency Thread")
        plt.xlabel("Hour")
        plt.ylabel("Average Latency")
        plt.grid()
        plt.show()
    def sinr_distribution(self):
        plt.figure(figsize=(8,5))
        plt.hist(self.data["SINR"],bins=5,edgecolor="black")
        plt.title("SINR Distribution")
        plt.xlabel("SINR")
        plt.ylabel("Frequency")
        plt.show()
    def rsrp_heatmap(self):
        rsrp_data=self.data.pivot_table(index="Site_ID",columns="Cell_ID",values="RSRP",aggfunc="mean")
        plt.figure(figsize=(8,5))
        sns.heatmap(rsrp_data,annot=True,fmt=".1f")
        plt.title("RSRP Heatmap")
        plt.show()
    def kpi_correlation_matrix(self):
        kpi_columns=["RSRP","SINR","Latency","Throughput","Packet_Loss","Connected_Users"]
        correlation_matrix=self.data[kpi_columns].corr()
        plt.figure(figsize=(10,7))
        sns.heatmap(correlation_matrix,annot=True,fmt=".2f")
        plt.title("KPI Correlation Matrix")
        plt.show()
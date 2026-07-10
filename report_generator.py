class ReportGenerator:
    def __init__(self, analyzer):
        self.analyzer = analyzer
    def generate_summary_report(self):
        print("\nNETWORK KPI REPORT")
        print("-" * 40)
        average_latency = self.analyzer.average_latency()
        print(f"Average Network Latency: "
              f"{average_latency:.2f} ms")
        peak_hour = self.analyzer.get_peak_traffic_hour()
        print(f"Peak Traffic Hour: {peak_hour}")
        print("\nAverage RSRP Per Site")
        rsrp_results = self.analyzer.average_rsrp_per_site()
        for site_id, rsrp in rsrp_results.items():
            print(f"{site_id}: {rsrp:.2f} dBm")
            print("\nWorst Performing Cells")
            worst_cells = self.analyzer.get_worst_cells()
            print(worst_cells[["Cell_ID","Network_Status","Severity_Score"]].to_string(index=False))
    def generate_statistics_report(self):

        print("\nKPI STATISTICS")
        print("-" * 40)

        statistics = (
            self.analyzer.calculate_kpi_statistics()
        )
        for kpi, values in statistics.items():

            print(f"\n{kpi}")

            for statistic, value in values.items():
                print(f"{statistic}: {value:.2f}")
    def generate_bad_kpi_report(self):

        print("\nBAD KPI REPORT")
        print("-" * 40)

        worst_cells = self.analyzer.get_worst_cells()

        bad_cells = worst_cells[
            worst_cells["Severity_Score"] > 0
        ]
        for _, cell in bad_cells.iterrows():

            print(f"\nCell ID: {cell['Cell_ID']}")
            print(
                f"Status: {cell['Network_Status']}"
            )
            print(
                f"Severity Score: "
                f"{cell['Severity_Score']}"
            )
    def generate_statistics_report(self):
        print("\nKPI STATISTICS")
        print("-" * 40)
        statistics = self.analyzer.calculate_kpi_statistics()
        for kpi, values in statistics.items():
            print(f"\n{kpi}")
            for statistic, value in values.items():
                print(f"{statistic}: {value:.2f}")
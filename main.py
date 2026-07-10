import pandas as pd
from pathlib import Path
from validator import KPIValidator
from analyzer import KPIAnalyzer
from report_generator import ReportGenerator
from visualisations import KPIVisualizer
def main():
    base_dir=Path(__file__).resolve().parent
    csv_path=base_dir/"data"/"network_kpi.csv"
    data=pd.read_csv(csv_path)
    print(data)
    print(data.columns.tolist())
    print(data.dtypes)
    validator=KPIValidator(data)
    if not validator.validate():
        print("Dataset Validation failed")
        return
    analyzer=KPIAnalyzer(data)
    report_generator=ReportGenerator(analyzer)
    visualizer=KPIVisualizer(data)
    report_generator.generate_summary_report()
    report_generator.generate_bad_kpi_report()
    report_generator.generate_statistics_report()
    visualizer.throughput_trend()
    visualizer.latency_trend()
    visualizer.sinr_distribution()
    visualizer.rsrp_heatmap()
    visualizer.kpi_correlation_matrix()
if __name__=="__main__":
    main()
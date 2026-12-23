
from weasyprint import HTML, CSS
import matplotlib.pyplot as plt
import io
import base64
import datetime
from app.services.sample import (
    performance_table, 
    investment_fee,
    fee_level,
    historical_data,
    trailing_return
    )




class FactSheet:
    def __init__(self):
        pass

    def generate_pdf(self):

        #historical data
        fund_historical_data = historical_data["graphData"]["fund"]
        index_historical_data = historical_data["graphData"]["index"]
        category_historical_data = historical_data["graphData"]["category"]



        label = ["percentileRank"]
        index_name = performance_table["indexName"]
        category_name = performance_table["categoryName"]
        #management fee
        if "actualInvestmentFees" in investment_fee and "managementFee" in investment_fee["actualInvestmentFees"]:
            management_fee = round(investment_fee["actualInvestmentFees"]["managementFee"], 2)
        else:
            management_fee = None

        #ongoing fee
        if "actualInvestmentFees" in investment_fee and "ongoingCost" in investment_fee["actualInvestmentFees"]:
            ongoing_fee = round(investment_fee["actualInvestmentFees"]["ongoingCost"], 2)
        else:
            ongoing_fee = None
        #percentile in fee level
        if "morningstarFeeLevelPercentileRank" in fee_level:
            percentile_fee_rank = fee_level["morningstarFeeLevelPercentileRank"]
        else:
            percentile_fee_rank = None
        # fee median in fee level
        if "median" in fee_level:
            fee_median = round(fee_level["median"], 2)
        else:
            fee_median = None
        #fee category in fee level
        if "name" in fee_level:
            fee_category = fee_level["name"]
        else:
            fee_category = None

        #conclusion based on fee level
        if percentile_fee_rank is not None and fee_median is not None:
            if percentile_fee_rank > 50:
                conclusion = "Above median"
            else:
                conclusion = "Below median"
        else:
            conclusion = None

        #bar chart for fund performance, index and category
        performance_data = []
        index_data = []
        category_data = []
        date_list = []
        for d in performance_table["table"]["columnDefs"]:
            date_list.append(d)
        
        for row in performance_table["table"]["growth10KReturnData"]:
            if row["label"] == "fund":
                performance_data = [float(d) if d else float("nan") for d in row["datum"]]
            elif row["label"] == "index":
                index_data = [float(d) if d else float("nan") for d in row["datum"]]
            elif row["label"] == "category":
                category_data = [float(d) if d else float("nan") for d in row["datum"]]

        all_performance = {
            "fund": performance_data,
            "index": index_data,
            "category": category_data
        }
        fig, ax = plt.subplots()


        res = ax.grouped_bar(all_performance, tick_labels=date_list, group_spacing=1)
        for container in res.bar_containers:
                ax.bar_label(container, padding=3)

        ax.set_xlabel("Time Period")
        ax.set_ylabel("Return")
        ax.legend()
        buf = io.BytesIO()
        plt.savefig(buf, format='png')
        buf.seek(0)
        performance_chart = base64.b64encode(buf.read()).decode('utf-8')
        buf.close()

        #historical data chart
        fig, ax = plt.subplots()
        for label, data in [("fund", fund_historical_data), ("index", index_historical_data), ("category", category_historical_data)]:
            dates = []
            values = []
            for dic in data:
                dates.append(datetime.datetime.strptime(dic["date"], "%Y-%m-%dT%H:%M:%S"))
                values.append(dic["value"]/100)
            ax.plot(dates, values, label=label)

        ax.set_xlabel("Time Period")
        ax.set_ylabel("Value")
        ax.set_title("Historical Data")
        buf = io.BytesIO()
        plt.savefig(buf, format='png')
        buf.seek(0)
        historical_chart = base64.b64encode(buf.read()).decode('utf-8')
        buf.close()

        trailing_performance_table = "<table border='1'><tr><th></th>"
        for col in trailing_return["columnDefs"]:
            trailing_performance_table += f"<th>{col}</th>"
        trailing_performance_table += "</tr>"

        for label, key in [("fund", "netReturn"), ("index", "totalReturnIndexNew"), ("category", "totalReturnCategoryNew")]:
            trailing_performance_table += f"<tr><td>{label}</td>"
            for row in trailing_return[key]:
                if row is None:
                    trailing_performance_table += "<td></td>"
                else:
                    trailing_performance_table += f"<td>{round(row, 2)}</td>"
            trailing_performance_table += "</tr>"
        trailing_performance_table += "</table>"

        #performance table
        table_html = "<table border='1'><tr><th></th>"
        for col in performance_table["table"]["columnDefs"]:
            table_html += f"<th>{col}</th>"
        table_html += "</tr>"
        for row in performance_table["table"]["growth10KReturnData"]:
            if row["label"] in label:
                table_html += "<tr>"
                table_html += f"<td>{row['label']}</td>"
                for datum in row["datum"]:
                    table_html += f"<td>{datum}</td>"
                table_html += "</tr>"
        table_html += "</table>"
        
        table_html += "<p><sup>1</sup> " + category_name + "</p>"
        table_html += "<p><sup>2</sup> " + index_name + "</p>"

        fee_table = f"""<table border='1'>
        <tr>
        <th>management fee</th>
        <th>ongoing fee</th>
        <th>median category<sup>3</sup></th>
        <th>percentile fee rank</th>
        <th>conclusion</th>
        <tr>
        <td>{management_fee}</td>
        <td>{ongoing_fee}</td>
        <td>{fee_median}</td>
        <td>{percentile_fee_rank}</td>
        <td>{conclusion}</td>
        </tr>
        </table>"""

        html_content = f"""<html><body> 
        <h1>IVO EM CORPORATE DEBT - PART R CAP EUR - UCITS - LU1165644672</h1>
        <h2>Management Objective</h2>
        <p>The investment objective of the Sub-fund is to outperform the following benchmark index over the recommended investment period of three years: the EURIBOR 3-month rate.</p>
        <h2>Net Performance</h2>
        <img src="data:image/png;base64,{performance_chart}" />
        <h2>Rank</h2>
        {table_html}
        <h2>Fees</h2>
        {fee_table}
        <p><sup>3</sup> {fee_category}</p>
        <h2>Historical Data</h2>
        <img src="data:image/png;base64,{historical_chart}" />
        <h2>Trailing Performance</h2>
        {trailing_performance_table}
        </body></html>"""



        css_content = """
        body { font-family: Arial, sans-serif; }
        h1 { color: #333; }
        h2 { color: #666; }
        p { color: #000; }
        """
        

        html = HTML(string=html_content)
        css = CSS(string=css_content) if css_content else None
        pdf = html.write_pdf(
            stylesheets=[css] if css else None
        )
        return pdf

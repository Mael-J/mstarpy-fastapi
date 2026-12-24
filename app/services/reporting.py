
from weasyprint import HTML, CSS
import matplotlib.pyplot as plt
from matplotlib.figure import Figure
from matplotlib.patches import Circle, FancyArrowPatch
import io
import base64
import datetime
from app.services.sample import (
    performance_table, 
    investment_fee,
    fee_level,
    historical_data,
    trailing_return,
    mifid,
    holding,
    sector
    )




class FactSheet:
    def __init__(self):
        pass




    def draw_sri_scale(self,sri, color="#2f3c56",
                    low_label="lower risk", high_label="higher risk",
                    scale=1.0, dpi=300):
        """Draw the PRIIPs Summary Risk Indicator (1 to 7).

        sri   : highlighted risk class, an int from 1 to 7
        color : color of the active risk class
        scale : size multiplier (1.0 is about 3.2 x 0.84 inches)
        dpi : resolution of the output image
        Returns the image buffer containing the figure.
        """
        if sri not in range(1, 8):
            raise ValueError(f"sri must be an integer from 1 to 7, got {sri!r}")

        buf = io.BytesIO()

        width, height = 318, 84          # drawing units
        fig = Figure(figsize=(width / 100 * scale, height / 100 * scale))
        ax = fig.add_axes([0, 0, 1, 1])
        ax.set_xlim(0, width)
        ax.set_ylim(height, 0)           # y grows downwards, like pixels
        ax.axis("off")

        pt = 0.72 * scale                # one drawing unit in points
        xs = [40 + 39.6 * i for i in range(7)]
        y, r = 22, 15.5

        ax.plot([xs[0], xs[-1]], [y, y], color=color, lw=2 * pt, zorder=1)

        for n, x in enumerate(xs, start=1):
            active = n == sri
            ax.add_patch(Circle((x, y), r, facecolor=color if active else "white",
                                edgecolor=color, lw=2 * pt, zorder=2))
            ax.text(x, y, str(n), ha="center", va="center_baseline",
                    fontsize=17 * pt, color="white" if active else color,
                    fontweight="bold" if active else "normal",
                    fontfamily="sans-serif", zorder=3)

        ax.add_patch(FancyArrowPatch(
            (19, 60), (299, 60), arrowstyle="<|-|>", color=color, lw=3 * pt,
            mutation_scale=16 * pt, shrinkA=0, shrinkB=0))

        text = dict(fontsize=14 * pt, color=color,
                    fontfamily="sans-serif")
        ax.text(295, 52, high_label, ha="right", va="baseline", **text)
        ax.text(22, 78, low_label, ha="left", va="baseline", **text)

        fig.savefig(buf, dpi=dpi, transparent=True)
        buf.seek(0)
        return buf


    def table_holding(self, page= "equityHoldingPage", max=5):
        """create the holding table for the specified page"""
        if page not in holding:
            return None
        page_type = {"equityHoldingPage" :"sector", "boldHoldingPage": "category", "otherHoldingPage": "category"}
        if page not in page_type.keys():
            return None
        col_name = page_type[page]
        table = f"<table><tr><th>name</th><th>{col_name}</th><th>weight</th></tr>"
        if not holding[page]["holdingList"]:
            return None
        for holding_item in holding[page]["holdingList"][:max]:
            if holding_item["superSectorName"] == 'cashAndEquivalents':
                continue
            if holding_item["sector"]:
                category = holding_item["sector"]
            elif holding_item["superSectorName"]:
                category = holding_item["superSectorName"]
            elif holding_item["morningstarCategory"]:
                category = holding_item["morningstarCategory"]
            else:
                category = "-"
            table += f"<tr><td>{holding_item['securityName']}</td><td>{category}</td><td>{round(holding_item['weighting'], 2)}</td></tr>"
        table += "</table>"
        return table

    def chart_breakdown(self,assetType):
        """chart of breakdown by asset type"""
        #bar chart for fund performance, index and category
        if assetType == "EQUITY":
            axis_name = "Sector"
        else:
            axis_name = "Category"
        fund_data = []
        index_data = []
        category_data = []
        sector_name = []
        for key, value in sector[assetType]["fundPortfolio"].items():
            if str(key) != "portfolioDate":
                sector_name.append(str(key))
                fund_data.append(value)
        
        for key, value in sector[assetType]["indexPortfolio"].items():
            if str(key) != "portfolioDate":
                index_data.append(value)

        for key, value in sector[assetType]["categoryPortfolio"].items():
            if str(key) != "portfolioDate":
                category_data.append(value)

        all_sector = {
            "fund": fund_data,
            "index": index_data,
            "category": category_data
        }
        fig, ax = plt.subplots()


        res = ax.grouped_bar(all_sector, tick_labels=sector_name, group_spacing=1)
        for container in res.bar_containers:
                ax.bar_label(container, padding=3)

        ax.set_xlabel(axis_name)
        ax.set_ylabel("Weighting")
        ax.legend()
        buf = io.BytesIO()
        plt.savefig(buf, format='png')
        buf.seek(0)
        return buf

    def generate_pdf(self):

        asset_type= sector["assetType"]

        #historical data
        fund_historical_data = historical_data["graphData"]["fund"]
        index_historical_data = historical_data["graphData"]["index"]
        category_historical_data = historical_data["graphData"]["category"]


        
        index_name = performance_table["indexName"]
        category_name = performance_table["categoryName"]
        #management fee
        if "actualInvestmentFees" in investment_fee and "managementFee" in investment_fee["actualInvestmentFees"]:
            management_fee = round(investment_fee["actualInvestmentFees"]["managementFee"], 2)
        else:
            management_fee = None

        #entry fee
        if "MaximumEntryCostAcquired" in mifid["Mifid"]:
            entry_fee = mifid["Mifid"]["MaximumEntryCostAcquired"]
        else:
            entry_fee = None
        #exit fee
        if "MaximumExitCostAcquired" in mifid["Mifid"]:
            exit_fee = mifid["Mifid"]["MaximumExitCostAcquired"]
        else:
            exit_fee = None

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

        #sri
        if "SummaryRiskIndicator" in mifid["Mifid"]:
            sri = mifid["Mifid"]["SummaryRiskIndicator"]
        else:
            sri = None


        #draw sri scale 
        if sri is not None:
            sri_chart_buf = self.draw_sri_scale(sri,scale=0.4)
            sri_chart = base64.b64encode(sri_chart_buf.read()).decode('utf-8')
            sri_chart_buf.close()
        else:
            sri_chart = None


        #bar chart for sector/category allocation
        if asset_type == "ALLOCATION":
            chart_equity_buf = self.chart_breakdown("EQUITY")
            chart_bond_buf = self.chart_breakdown("FIXEDINCOME")
        elif asset_type == "EQUITY":
            chart_equity_buf = self.chart_breakdown("EQUITY")
            chart_bond_buf = None
        elif asset_type == "FIXEDINCOME":
            chart_equity_buf = None
            chart_bond_buf = self.chart_breakdown("FIXEDINCOME")

        if chart_equity_buf is not None:
            chart_equity = base64.b64encode(chart_equity_buf.read()).decode('utf-8')
            chart_equity_buf.close()
        else:
            chart_equity = None

        if chart_bond_buf is not None:
            chart_bond = base64.b64encode(chart_bond_buf.read()).decode('utf-8')
            chart_bond_buf.close()
        else:
            chart_bond = None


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
                    trailing_performance_table += "<td>-</td>"
                else:
                    trailing_performance_table += f"<td>{round(row, 2)}</td>"
            trailing_performance_table += "</tr>"
        trailing_performance_table += "</table>"

        #performance table
        table_rank = "<table border='1'><tr><th></th>"
        for col in performance_table["table"]["columnDefs"]:
            table_rank += f"<th>{col}</th>"
        table_rank += "</tr>"
        for row in performance_table["table"]["growth10KReturnData"]:
            if row["label"] in ["percentileRank"]:
                table_rank += "<tr>"
                table_rank += f"<td>{row['label']}</td>"
                for datum in row["datum"]:
                    table_rank += f"<td>{datum}</td>"
                table_rank += "</tr>"
        table_rank += "</table>"
        
        table_rank += "<p><sup>1</sup> " + category_name + "</p>"
        table_rank += "<p><sup>2</sup> " + index_name + "</p>"

        fee_table = f"""<table border='1'>
        <tr>
        <th>management fee</th>
        <th>entry fee max</th>
        <th>exit fee max</th>
        <th>ongoing fee</th>
        <th>median category<sup>3</sup></th>
        <th>percentile fee rank</th>
        <th>conclusion</th>
        <tr>
        <td>{management_fee}</td>
        <td>{entry_fee}</td>
        <td>{exit_fee}</td>
        <td>{ongoing_fee}</td>
        <td>{fee_median}</td>
        <td>{percentile_fee_rank}</td>
        <td>{conclusion}</td>
        </tr>
        </table>"""

        table_holding_equity = self.table_holding("equityHoldingPage")
        table_holding_bond = self.table_holding("boldHoldingPage")
        table_holding_other = self.table_holding("otherHoldingPage")

        html_content = f"""<html><body> 
        <h1>IVO EM CORPORATE DEBT - PART R CAP EUR - UCITS - LU1165644672</h1>
        <h2>Management Objective</h2>
        <p>The investment objective of the Sub-fund is to outperform the following benchmark index over the recommended investment period of three years: the EURIBOR 3-month rate.</p>
        <h2>Net Performance</h2>
        <img src="data:image/png;base64,{performance_chart}" />
        <h2>Rank</h2>
        {table_rank}
        <h2>Fees</h2>
        {fee_table}
        <p><sup>3</sup> {fee_category}</p>
        <h2>Risk Indicator</h2>
        {f"<img src='data:image/png;base64,{sri_chart}' />" if sri_chart else "<p>No SRI data available.</p>"}
        <h2>Historical Data</h2>
        <img src="data:image/png;base64,{historical_chart}" />
        <h2>Trailing Performance</h2>
        {trailing_performance_table}
        <h2>Holdings</h2>
        {f"<h3>Equity Holdings</h3>{table_holding_equity}" if table_holding_equity else ""}
        {f"<h3>Bond Holdings</h3>{table_holding_bond}" if table_holding_bond else ""}
        {f"<h3>Other Holdings</h3>{table_holding_other}" if table_holding_other else ""}
        {f"<h2>Sector Allocation</h2><img src='data:image/png;base64,{chart_equity}' />" if chart_equity else ""}

        {f"<h2>Fixed Income Allocation</h2><img src='data:image/png;base64,{chart_bond}' />" if chart_bond else ""}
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

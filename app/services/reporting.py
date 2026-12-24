
from importlib.resources import path

from weasyprint import HTML, CSS
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.figure import Figure
from matplotlib.patches import Circle, FancyArrowPatch
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Rectangle
from matplotlib.figure import Figure
from matplotlib.patches import Circle, FancyBboxPatch, PathPatch, Polygon
from matplotlib.path import Path
from matplotlib.textpath import TextPath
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
    sector,
    esg, carbon
    )


GREEN, GREY, DARK = "#88bd40", "#666666", "#111111"

DARK_LIGHT_BLUE = "#162e5a"
LIGHT_BLUE = "#eef4ff"
MAIN_COLOR = "#a59fd3"
SECONDARY_COLOR = "#f3f2ff"
MAIN_COLOR_PINK = "#d39fc3"




class FactSheet:
    def __init__(self):
        pass


    
    def draw_esg_scale(self,score, benchmark=None, vmin=0, vmax=50,
                    title="Score ESG Entreprise",
                    low_label="Risque négligeable", high_label="Risque extrême",
                    scale=1.0, dpi=300, main_color= GREEN, list_color=["#82c785", "#fbd97a", "#f6ab6b", "#f47e62"]):
        """Draw an ESG risk gauge.

        score     : value shown in the green bubble, with a dot on the bar
        benchmark : optional value shown in the white bubble, with a dashed line
        path      : optional output file (.svg, .pdf, .png)
        Returns the matplotlib Figure.
        """
        buf = io.BytesIO()
        for value in (score, benchmark):
            if value is not None and not vmin <= value <= vmax:
                raise ValueError(f"{value} is outside {vmin}-{vmax}")

        W, H = 416, 300
        fig = Figure(figsize=(W / 100 * scale, H / 100 * scale))
        ax = fig.add_axes([0, 0, 1, 1])
        ax.set_xlim(0, W)
        ax.set_ylim(H, 0)
        ax.set_autoscale_on(False)
        ax.axis("off")
        pt = 0.72 * scale

        def text(x, y, s, size, color=GREY, ha="left", bold=False, z=5, va="baseline"):
            # Text as a path, narrowed to mimic the condensed font of the original
            tp = TextPath((0, 0), s, size=size,
                        prop={"family": "sans-serif",
                                "weight": "bold" if bold else "normal"})
            verts = tp.vertices * [0.85, -1]
            width = tp.get_extents().x1 * 0.85
            x -= {"left": 0, "center": width / 2, "right": width}[ha]
            if va == "center":
                y += size * 0.36  # half the height of a capital letter
            ax.add_patch(PathPatch(Path(verts + [x, y], tp.codes),
                                facecolor=color, lw=0, zorder=z))

        left, right, mid, h = 24, 393, 147, 37

        def to_x(v):  # inset so the markers stay inside the rounded ends
            return left + (v - vmin) / (vmax - vmin) * (right - left)

        # Gradient bar clipped to a pill shape
        bar = FancyBboxPatch((left + h / 2, mid), right - left - h, 0.01,
                            boxstyle=f"round,pad={h / 2}", lw=0, facecolor="none")
        ax.add_patch(bar)
        cmap = LinearSegmentedColormap.from_list(
            "esg", list_color)
        gradient = ax.imshow(np.linspace(0, 1, 512)[None, :], cmap=cmap,
                            extent=(left, right, mid + h / 2, mid - h / 2),
                            aspect="auto", zorder=1)
        gradient.set_clip_path(bar)

        text(left, 43, title, 19, DARK, bold=True)
        text(left, 117, f"{vmin:g}", 20)
        text(right, 117, f"{vmax:g}", 20, ha="right")
        text(left, 194, low_label, 20, z=2)
        text(right, 194, high_label, 20, ha="right", z=2)

        def box(cx, top, w, height, face, edge):
            bx = min(max(cx - w / 2, 2), W - w - 2)
            ax.add_patch(FancyBboxPatch(
                (bx, top), w, height, boxstyle="round,pad=0,rounding_size=5",
                facecolor=face, edgecolor=edge, lw=1.3 * pt, zorder=3))
            return bx

        # Score: dot on the bar and green bubble above
        x = to_x(score)
        ax.add_patch(Circle((x, mid), 7.5, fc="none", ec=main_color, lw=2 * pt, zorder=4))
        ax.add_patch(Circle((x, mid), 3.5, fc=main_color, lw=0, zorder=4))
        bx = box(x + 41, 68, 86, 49, main_color, main_color)
        ax.add_patch(Polygon([(bx, 105), (x - 2, 134), (bx + 20, 117)],
                            fc=main_color, lw=0, zorder=3))
        text(bx + 43, 106, f"{score:.2f}", 31, DARK, ha="center")

        # Benchmark: dashed line and white bubble below
        if benchmark is not None:
            b = to_x(benchmark)
            ax.plot([b, b], [mid - 19, mid + 19], color="#555555", lw=3 * pt,
                    ls=(0, (2.2, 1.2)), zorder=2)
            bx = box(b - 42, 178, 86, 49, "white", main_color)
            tip = [(bx + 61, 178.5), (b - 5, mid + 15), (bx + 80, 178.5)]
            ax.add_patch(Polygon(tip, closed=True, fc="white", lw=0, zorder=3.1))
            ax.plot(*zip(*tip), color=main_color, lw=1.3 * pt, zorder=3.2)
            text(bx + 43, 216, f"{benchmark:.2f}", 31, DARK, ha="center")
            ax.add_patch(Rectangle((10, 270), 20, 20, facecolor="white", edgecolor=main_color, lw=1.3 * pt, zorder=3))
            #legend at the bottom left
            text(35, 280, "Category", 20, DARK, ha="left", va="center")
        ax.add_patch(Rectangle((10, 240), 20, 20, facecolor=main_color, edgecolor="none", lw=0, zorder=3))
        text(35, 250, "Fund", 20, DARK, ha="left", va="center")

        fig.savefig(buf, dpi=dpi, facecolor="white")
        buf.seek(0)
        return buf




    def draw_sri_scale(self,sri, color=MAIN_COLOR,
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
                if value is None:
                    fund_data.append(value)
                else:
                    fund_data.append(round(value,2))
        
        for key, value in sector[assetType]["indexPortfolio"].items():
            if str(key) != "portfolioDate":
                if value is None:
                    index_data.append(value)
                else:
                    
                    index_data.append(round(value,2))

        for key, value in sector[assetType]["categoryPortfolio"].items():
            if str(key) != "portfolioDate":
                if value is None:
                    category_data.append(value)
                else:
                    category_data.append(round(value,2))

        all_sector = {
            "fund": fund_data,
            "index": index_data,
            "category": category_data
        }
        fig, ax = plt.subplots()


        res = ax.grouped_bar(all_sector, tick_labels=sector_name, group_spacing=1, colors=[MAIN_COLOR, SECONDARY_COLOR, DARK_LIGHT_BLUE])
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

        if datetime.date.today() >= datetime.date(datetime.date.today().year, 12, 1) and datetime.date.today() <= datetime.date(datetime.date.today().year+1, 1, 6):
            logo = r"app/asset/logo_albertine_noel.png"
        else:
            logo = r"app/asset/logo_albertine.png"
        logo = base64.b64encode(open(logo, "rb").read()).decode('utf-8')
        asset_type= sector["assetType"]

        #esg porfolio score
        fund_esg_score = esg["esgData"]["fundSustainabilityScore"]
        category_esg_score = esg["esgData"]["currentSustainabilityScoreGlobalCategoryAverage"]
        sov_fund_esg_score = esg["esgData"]["portfolioSovereignsustainabilityscore"]
        sov_category_esg_score = esg["esgData"]["historicalSovereignSustainabilityCategoryAverage"]
        fund_carbon_score = carbon["portfolioCarbonRiskScore"]
        category_carbon_score = carbon["carbonRiskScoreCategoryAverage"]

        corpo_esg_scale_buf = self.draw_esg_scale(fund_esg_score, category_esg_score, scale=0.2)
        corpo_esg_scale = base64.b64encode(corpo_esg_scale_buf.read()).decode('utf-8')
        corpo_esg_scale_buf.close()

        sov_esg_scale_buf = self.draw_esg_scale(sov_fund_esg_score, sov_category_esg_score, scale=0.2)
        sov_esg_scale = base64.b64encode(sov_esg_scale_buf.read()).decode('utf-8')
        sov_esg_scale_buf.close()

        carbon_scale_buf = self.draw_esg_scale(fund_carbon_score, category_carbon_score, scale=0.2, main_color="#5e69e3ff", list_color=["#2b033d", "#010b7a", "#89137f", "#f47e62"])
        carbon_scale = base64.b64encode(carbon_scale_buf.read()).decode('utf-8')
        carbon_scale_buf.close()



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
            sri_chart_buf = self.draw_sri_scale(sri,scale=0.3)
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
                performance_data = [round(float(d),2) if d else float("nan") for d in row["datum"]]
            elif row["label"] == "index":
                index_data = [round(float(d),2) if d else float("nan") for d in row["datum"]]
            elif row["label"] == "category":
                category_data = [round(float(d),2) if d else float("nan") for d in row["datum"]]

        all_performance = {
            "fund": performance_data,
            "index": index_data,
            "category": category_data
        }
        fig, ax = plt.subplots()


        res = ax.grouped_bar(all_performance, tick_labels=date_list, group_spacing=1, colors=[MAIN_COLOR, SECONDARY_COLOR, DARK_LIGHT_BLUE])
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
        for label, data, color in [("fund", fund_historical_data, MAIN_COLOR), ("index", index_historical_data, SECONDARY_COLOR), ("category", category_historical_data, DARK_LIGHT_BLUE)]:
            dates = []
            values = []
            for dic in data:
                dates.append(datetime.datetime.strptime(dic["date"], "%Y-%m-%dT%H:%M:%S"))
                values.append(dic["value"]/100)
            ax.plot(dates, values, label=label, color=color)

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

        disclaimer = """The data presented in this report is sourced from publicly available information on Morningstar.com. The data is collected through web scraping, and neither Albertine nor this report is affiliated with, endorsed by, or commercially associated with Morningstar.

                    This report is provided solely as a demonstration of the reporting system's capabilities and for informational purposes only. It does not constitute investment advice, a recommendation, or an offer to buy or sell any financial instrument.

                    Albertine makes no representations or warranties, express or implied, regarding the accuracy, completeness, or timeliness of the data presented and accepts no liability for any errors or omissions"""

        html_content = f"""<html><body> 
        <img src="data:image/png;base64,{logo}" />
        <h1>IVO EM CORPORATE DEBT - PART R CAP EUR - UCITS - LU1165644672</h1>
        <h2>Management Objective</h2>
        <p>The investment objective of the Sub-fund is to outperform the following benchmark index over the recommended investment period of three years: the EURIBOR 3-month rate.</p>
        <h2>Calendar Performance</h2>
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
        {f"<h2>Corporate ESG Scale</h2><img src='data:image/png;base64,{corpo_esg_scale}' />" if corpo_esg_scale else ""}
        {f"<h2>Sovereign ESG Scale</h2><img src='data:image/png;base64,{sov_esg_scale}' />" if sov_esg_scale else ""}
        {f"<h2>Carbon Scale</h2><img src='data:image/png;base64,{carbon_scale}' />" if carbon_scale else ""}
        <h2>Disclaimer</h2>
        <p>{disclaimer}</p>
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

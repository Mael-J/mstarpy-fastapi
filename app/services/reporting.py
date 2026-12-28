"""Two-page A4 fund factsheet (matplotlib SVG charts + WeasyPrint)."""
import base64
import datetime
import io
from html import escape
from pathlib import Path

import matplotlib.dates as mdates
import numpy as np
from matplotlib import rc_context
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.figure import Figure
from matplotlib.patches import Circle, FancyBboxPatch
from matplotlib.ticker import MaxNLocator, PercentFormatter
from weasyprint import CSS, HTML
from app.services.fund import FundService
from app.core.dependencies import MstarSession

GREEN, GREY, DARK = "#88bd40", "#666666", "#111111"
DARK_LIGHT_BLUE = "#162e5a"
LIGHT_BLUE = "#eef4ff"
MAIN_COLOR = "#a59fd3"
SECONDARY_COLOR = "#f3f2ff"
MAIN_COLOR_PINK = "#d39fc3"
CARBON_COLOR = "#5e69e3"
ESG_COLORS = ["#82c785", "#fbd97a", "#f6ab6b", "#f47e62"]
CARBON_COLORS = ["#2b033d", "#010b7a", "#89137f", "#f47e62"]

SERIES = [("fund", "Fund", MAIN_COLOR),
          ("index", "Index", MAIN_COLOR_PINK),
          ("category", "Category", DARK_LIGHT_BLUE),
          ("fundNav", "Fund", MAIN_COLOR),
          ("categoryNav", "Category", DARK_LIGHT_BLUE),
          ]




DISCLAIMER = (
    "The data presented in this report is sourced from publicly available "
    "information on Morningstar.com. The data is collected through web scraping, "
    "and neither Albertine nor this report is affiliated with, endorsed by, or "
    "commercially associated with Morningstar. This report is provided solely as "
    "a demonstration of the reporting system's capabilities and for informational "
    "purposes only. It does not constitute investment advice, a recommendation, or "
    "an offer to buy or sell any financial instrument. Albertine makes no "
    "representations or warranties, express or implied, regarding the accuracy, "
    "completeness, or timeliness of the data presented and accepts no liability "
    "for any errors or omissions."
)

CHART_STYLE = {
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "Liberation Sans", "DejaVu Sans"],
    "font.size": 7.5,
    "text.color": DARK_LIGHT_BLUE,
    "axes.labelcolor": GREY,
    "axes.edgecolor": "#d5d9e2",
    "xtick.color": GREY,
    "ytick.color": GREY,
}


# ---------------------------------------------------------------- helpers
def _escape(value):
    return escape(str(value)) if value is not None else ""
def _number(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _fmt(value, suffix="", digits=2):
    number = _number(value)
    return "-" if number is None else f"{number:.{digits}f}{suffix}"


def _svg(fig):
    buf = io.BytesIO()
    fig.savefig(buf, format="svg", transparent=True)
    return "data:image/svg+xml;base64," + base64.b64encode(buf.getvalue()).decode()


def _img(src, css_class):
    return f'<img class="{css_class}" src="{src}">' if src else '<p class="empty">No data available.</p>'


def _table(header, rows, css_class=""):
    head = "".join(f"<th>{_escape(str(c))}</th>" for c in header)
    body = "".join(
        "<tr>" + "".join(f"<td>{_escape(str(c))}</td>" for c in row) + "</tr>"
        for row in rows
    )
    return f'<table class="{css_class}"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>'


def _clean_axes(ax, grid="y"):
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.tick_params(length=0)
    ax.grid(axis=grid, color="#e8e9f2", linewidth=0.7)
    ax.set_axisbelow(True)


def _legend(fig, ax):
    handles, labels = ax.get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper right", ncol=3, frameon=False,
               handlelength=1.2, handleheight=0.8)


class FactSheet:
    def __init__(self, code:str, session: MstarSession):
        fundService = FundService(session)
        self.code = code
        self.fund_name = fundService.get_fund_name(code)
        self.carbon = fundService.get_fund_carbon_metrics(code)
        self.fee_level = fundService.get_fund_fee_level(code)
        self.historical_data = fundService.get_fund_historical_data(code)
        self.holding = fundService.get_fund_position(code)
        self.investment_fee = fundService.get_fund_investment_fee(code)
        self.mifid = fundService.get_fund_fee_mifid(code)
        self.performance_table = fundService.get_fund_performance_table(code)
        self.sector = fundService.get_fund_sector(code)
        self.trailing_return = fundService.get_fund_trailing_return(code)
        self.investment_strategy = fundService.get_fund_investment_strategy(code)
        self.esg = fundService.get_fund_esg_data(code)

    # ------------------------------------------------------------ charts

    def calendar_chart(self):
        columns = self.performance_table["table"]["columnDefs"]
        rows = {r["label"]: r["datum"] for r in self.performance_table["table"]["growth10KReturnData"]}
        x = np.arange(len(columns))
        fig = Figure(figsize=(7.0, 2.05), layout="constrained")
        ax = fig.subplots()
        find_fund = False
        find_category = False
        reworked_SERIES = []
        if rows.get("fund"):
            reworked_SERIES.append(("fund", "Fund", MAIN_COLOR))
        else:
            reworked_SERIES.append(("fundNav", "Fund", MAIN_COLOR))
        reworked_SERIES.append(("index", "Index", MAIN_COLOR_PINK))
        if rows.get("categoryNav"):
            find_category = True
            reworked_SERIES.append(("categoryNav", "Category", DARK_LIGHT_BLUE))
        if rows.get("category"):
            find_category = True
            reworked_SERIES.append(("category", "Category", DARK_LIGHT_BLUE))

        for i, (key, label, color) in enumerate(reworked_SERIES):
            if find_fund and key == "fundNav":
                continue
            if find_category and key == "category":
                continue
            if find_category == False and key == "categoryNav":
                continue
            values = [_number(v) for v in rows.get(key, [])]
            values += [None] * (len(columns) - len(values))
            heights = [np.nan if v is None else v for v in values[:len(columns)]]
            ax.bar(x + (i - 1) * 0.26, heights, width=0.23, color=color, label=label)
        ax.set_xticks(x, columns)
        ax.axhline(0, color=GREY, linewidth=0.6)
        ax.yaxis.set_major_formatter(PercentFormatter(decimals=0))
        _clean_axes(ax)
        ax.spines["bottom"].set_visible(False)
        ax.set_title(" ", fontsize=7)  # room for the legend
        _legend(fig, ax)
        return _svg(fig)

    def historical_chart(self):
        fig = Figure(figsize=(7.0, 2.05), layout="constrained")
        ax = fig.subplots()
        rows = self.historical_data["graphData"]
        find_fund = False
        find_category = False
        if rows.get("fund"):
            find_fund = True
        if rows.get("category"):
            find_category = True
        for key, label, color in SERIES:
            if find_fund and key == "fundNav":
                continue
            if find_category and key == "categoryNav":
                continue
            points = [p for p in rows.get(key, [])
                      if p.get("value") is not None]
            if not points:
                continue
            dates = [datetime.datetime.fromisoformat(p["date"]) for p in points]
            values = [p["value"] / 100 for p in points]
            ax.plot(dates, values, label=label, color=color,
                    linewidth=1.8 if key == "fund" else 1.1,
                    zorder=3 if key == "fund" else 2)
            if key == "fund":
                ax.fill_between(dates, values, min(values), color=color, alpha=0.14, linewidth=0)
                ax.plot(dates[-1], values[-1], "o", color=color, markersize=4)
                ax.annotate(f"{values[-1]:.1f}", (dates[-1], values[-1]), xytext=(5, 0),
                            textcoords="offset points", va="center", fontweight="bold")
        if not ax.lines:
            return None
        locator = mdates.AutoDateLocator(maxticks=8)
        ax.xaxis.set_major_locator(locator)
        ax.xaxis.set_major_formatter(mdates.ConciseDateFormatter(locator))
        ax.yaxis.set_major_locator(MaxNLocator(5))
        ax.margins(x=0.01)
        _clean_axes(ax)
        ax.set_title(" ", fontsize=7)
        _legend(fig, ax)
        return _svg(fig)

    def chart_breakdown(self, asset_type):
        """Horizontal bars of the sector (equity) or category (bond) weights."""
        data = self.sector[asset_type]
        portfolios = [data.get(f"{key}Portfolio", {}) for key, _, _ in SERIES if key not in ("fundNav", "categoryNav")]
        names = [k for k, v in portfolios[0].items()
                 if k != "portfolioDate" and any(_number(p.get(k)) for p in portfolios)]
        names.sort(key=lambda k: _number(portfolios[0].get(k)) or 0, reverse=True)
        names = names[:8]
        if not names:
            return None
        y = np.arange(len(names))
        fig = Figure(figsize=(3.45, 2.5), layout="constrained")
        ax = fig.subplots()
        for i, ((key, label, color), portfolio) in enumerate(zip(SERIES, portfolios)):
            if key in ("fundNav", "categoryNav"):
                continue
            values = [_number(portfolio.get(n)) or 0 for n in names]
            ax.barh(y + (i - 1) * 0.26, values, height=0.24, color=color, label=label)
        ax.set_yticks(y, [_humanize(n) for n in names])
        ax.invert_yaxis()
        ax.xaxis.set_major_formatter(PercentFormatter(decimals=0))
        _clean_axes(ax, grid="x")
        ax.spines["bottom"].set_visible(False)
        ax.set_title(" ", fontsize=7)
        _legend(fig, ax)
        return _svg(fig)

    def draw_esg_scale(self, score, benchmark=None, vmin=0, vmax=50,
                       colors=ESG_COLORS, marker_color=GREEN):
        """Slim gradient gauge: dot = fund, dashed line = category."""
        if _number(score) is None:
            return None
        fig = Figure(figsize=(2.2, 0.34))
        ax = fig.add_axes([0, 0, 1, 1])
        ax.set_xlim(0, 220)
        ax.set_ylim(0, 34)
        ax.axis("off")
        left, right, mid, h = 10, 210, 17, 11

        def to_x(value):
            return left + (min(max(value, vmin), vmax) - vmin) / (vmax - vmin) * (right - left)

        # thin vertical slices inside a pill: stays fully vector in the SVG
        pill = FancyBboxPatch((left, mid - h / 2), right - left, h, lw=0, facecolor="none",
                              boxstyle=f"round,pad=0,rounding_size={h / 2}")
        ax.add_patch(pill)
        cmap = LinearSegmentedColormap.from_list("gauge", colors)
        edges = np.linspace(left, right, 101)
        for i, (a, b) in enumerate(zip(edges[:-1], edges[1:])):
            band = ax.axvspan(a, b + 0.4, (mid - h / 2) / 34, (mid + h / 2) / 34,
                              color=cmap(i / 99), lw=0)
            band.set_clip_path(pill)
        if _number(benchmark) is not None:
            b = to_x(float(benchmark))
            ax.plot([b, b], [mid - 12, mid + 12], color=DARK, lw=1.2, ls=(0, (2, 1.2)), zorder=3)
        x = to_x(float(score))
        ax.add_patch(Circle((x, mid), 9, fc="white", ec=marker_color, lw=1.6, zorder=4))
        ax.add_patch(Circle((x, mid), 4, fc=marker_color, lw=0, zorder=5))
        return _svg(fig)

    def draw_sri_scale(self, sri, color=MAIN_COLOR,
                       low_label="lower risk", high_label="higher risk"):
        """PRIIPs Summary Risk Indicator (1 to 7)."""
        if sri not in range(1, 8):
            return None
        fig = Figure(figsize=(2.2, 0.55))
        ax = fig.add_axes([0, 0, 1, 1])
        ax.set_xlim(0, 220)
        ax.set_ylim(0, 55)
        ax.axis("off")
        xs = [16 + 31.3 * i for i in range(7)]
        ax.plot([xs[0], xs[-1]], [36, 36], color=color, lw=1, zorder=1)
        for n, x in enumerate(xs, start=1):
            active = n == sri
            ax.add_patch(Circle((x, 36), 12 if active else 10, fc=color if active else "white",
                                ec=color, lw=1.1, zorder=2))
            ax.text(x, 36, str(n), ha="center", va="center_baseline", zorder=3,
                    fontsize=9 if active else 7.5, color="white" if active else color,
                    fontweight="bold" if active else "normal")
        ax.text(6, 6, low_label, ha="left", color=GREY, fontsize=6.5)
        ax.text(214, 6, high_label, ha="right", color=GREY, fontsize=6.5)
        return _svg(fig)

    # ------------------------------------------------------------ blocks

    def table_holding(self, page="equityHoldingPage", max_rows=5):
        """Top holdings of one page, or None if there are none."""
        items = (self.holding.get(page) or {}).get("holdingList") or []
        items = [h for h in items if h.get("superSectorName") != "cashAndEquivalents"]
        if not items:
            return None
        column = "Sector" if page == "equityHoldingPage" else "Category"
        rows = []
        for h in items[:max_rows]:
            category = (h.get("sector") or h.get("superSectorName")
                        or h.get("morningstarCategory") or "-")
            rows.append([h.get("securityName", "-"), _humanize(category),
                         _fmt(h.get("weighting"), " %")])
        return _table(["Name", column, "Weight"], rows, "holdings")

    def _trailing_table(self):
        rows = []
        for (_, label, _), key in zip(SERIES, ("totalReturnNAV", "totalReturnIndexNew",
                                               "totalReturnCategoryNew")):
            rows.append([label] + [_fmt(v) for v in self.trailing_return.get(key, [])])
        return _table(["%"] + list(self.trailing_return["columnDefs"]), rows, "numbers")

    def _calendar_table(self):
        table = self.performance_table["table"]
        labels = {"fund": "Fund", "index": "Index (1)", 
                  "category": "Category (2)",
                  "categoryNav" : "Category (2)",
                  "percentileRank": "Percentile rank"}
        by_label = {r["label"]: r["datum"] for r in table["growth10KReturnData"]}
        rows = []
        for key, label in labels.items():
            if key in by_label:
                digits = 0 if key == "percentileRank" else 2
                rows.append([label] + [_fmt(v, digits=digits) for v in by_label[key]])
        return _table(["%"] + list(table["columnDefs"]), rows, "numbers")

    def _fees(self):
        fees = self.investment_fee.get("actualInvestmentFees") or {}
        costs = self.mifid.get("Mifid") or {}
        median = _number(self.fee_level.get("median"))
        rank = _number(self.fee_level.get("morningstarFeeLevelPercentileRank"))
        conclusion = "-"
        if median is not None and rank is not None:
            conclusion = "Above median" if rank > 50 else "Below median"
        return _table(
            ["Management", "Max entry", "Max exit", "Ongoing", "Category median (3)",
             "Fee rank", "Conclusion"],
            [[_fmt(fees.get("managementFee"), " %"),
              _fmt(costs.get("MaximumEntryCostAcquired"), " %"),
              _fmt(costs.get("MaximumExitCostAcquired"), " %"),
              _fmt(fees.get("ongoingCost"), " %"),
              _fmt(median, " %"), _fmt(rank, digits=0), conclusion]],
            "numbers",
        )

    def _gauge_card(self, title, score, average, **style):
        image = self.draw_esg_scale(score, average, **style)
        return f"""<div class="card"><h3>{title}</h3>
          <div class="big">{_fmt(score)}</div>
          <div class="muted">Category: {_fmt(average)}</div>
          {_img(image, "gauge")}
          <div class="scale"><span>0 · low risk</span><span class="r">high risk · 50</span></div></div>"""

    def _logo(self):
        today = datetime.date.today()
        christmas = today.month == 12 or (today.month == 1 and today.day <= 6)
        path = Path("app/asset") / ("logo_albertine_noel.png" if christmas else "logo_albertine.png")
        return "data:image/png;base64," + base64.b64encode(path.read_bytes()).decode()

    # ------------------------------------------------------------ document

    def _build_html(self, holding_rows):
        asset_type = self.sector.get("assetType")
        fees = self.investment_fee.get("actualInvestmentFees") or {}
        sri = (self.mifid.get("Mifid") or {}).get("SummaryRiskIndicator")

        allocations = []
        for kind, title in (("EQUITY", "Sector allocation"),
                            ("FIXEDINCOME", "Fixed income allocation")):
            if asset_type in (kind, "ALLOCATION"):
                allocations.append((title, self.chart_breakdown(kind)))
        allocation_html = "".join(
            f'<div class="cell"><h2>{title}</h2>{_img(src, "allocation")}</div>'
            for title, src in allocations
        )

        holdings_html = ""
        for page, title in (("equityHoldingPage", "Top equity holdings"),
                            ("boldHoldingPage", "Top bond holdings"),
                            ("otherHoldingPage", "Other holdings")):
            table = self.table_holding(page, holding_rows)
            if table:
                holdings_html += f"<h2>{title}</h2>{table}"

        trailing = dict(zip(self.trailing_return["columnDefs"], self.trailing_return.get("totalReturnNAV", [])))
        # longest period that actually has a value
        last_period = next((k for k in reversed(list(trailing))
                            if _number(trailing[k]) is not None), "-")

        return f"""<html><body>
        <header>
          <img src="{self._logo()}">
          <div class="date">Fund factsheet · {datetime.date.today():%d/%m/%Y}</div>
          <h1>{_escape(self.fund_name.get("fund_name"))}</h1>
          <div class="muted">ISIN {escape(self.fund_name.get("fund_isin"))}</div>
        </header>

        <div class="row">
          <div class="cell card"><h3>Trailing return ({_escape(str(last_period))})</h3>
            <div class="big">{_fmt(trailing.get(last_period), " %")}</div></div>
          <div class="cell card"><h3>Ongoing fee</h3>
            <div class="big">{_fmt(fees.get("ongoingCost"), " %")}</div></div>
          <div class="cell card"><h3>Summary risk indicator</h3>
            {_img(self.draw_sri_scale(sri), "sri")}</div>
        </div>

        <h2>Management objective</h2>
        <p class="objective">{_escape(self.investment_strategy.get("investmentStrategy"))}</p>
        <h2>Growth over time</h2>
        {_img(self.historical_chart(), "wide")}
        <h2>Calendar performance</h2>
        {_img(self.calendar_chart(), "wide")}
        {self._calendar_table()}
        <h2>Trailing performance</h2>
        {self._trailing_table()}

        <div class="page2">
          <h2>Fees</h2>
          {self._fees()}
          <div class="row">{allocation_html}</div>
          {holdings_html}
          <h2>Sustainability</h2>
          <div class="row">
            {self._gauge_card("Corporate ESG risk",
                self.esg["esgData"].get("fundSustainabilityScore"),
                self.esg["esgData"].get("currentSustainabilityScoreGlobalCategoryAverage"))}
            {self._gauge_card("Sovereign ESG risk",
                self.esg["esgData"].get("portfolioSovereignsustainabilityscore"),
                self.esg["esgData"].get("historicalSovereignSustainabilityCategoryAverage"))}
            {self._gauge_card("Carbon risk",
                self.carbon.get("portfolioCarbonRiskScore"),
                self.carbon.get("carbonRiskScoreCategoryAverage"),
                colors=CARBON_COLORS, marker_color=CARBON_COLOR)}
          </div>
          <div class="notes">
            (1) {_escape(str(self.performance_table.get("indexName", "-")))} ·
            (2) {_escape(str(self.performance_table.get("categoryName", "-")))} ·
            (3) {_escape(str(self.fee_level.get("name", "-")))}
          </div>
          <div class="disclaimer">{DISCLAIMER}</div>
        </div>
        </body></html>"""

    def generate_pdf(self):
        """Return the PDF as bytes, guaranteed to be at most 2 pages."""
        css = CSS(string=STYLESHEET)
        with rc_context(CHART_STYLE):
            # shorten the holdings lists until everything fits
            for holding_rows in (5, 4, 3):
                document = HTML(string=self._build_html(holding_rows)).render(stylesheets=[css])
                if len(document.pages) <= 2:
                    
                    return {"status" : 200, 
                            "mesage" : "File created", 
                            "filename" : f"{self.fund_name.get('fund_name', self.code)}_fact_sheet.pdf",
                            "content" : document.write_pdf()}
        return {"status" : 400,
                "mesage" : "File could not be created",
        }
        


def _humanize(name):
    """'consumerCyclical' -> 'Consumer cyclical'."""
    text = str(name)
    if " " in text or text.isupper():
        return text
    spaced = "".join(f" {c.lower()}" if c.isupper() else c for c in text).strip()
    return spaced[:1].upper() + spaced[1:]


STYLESHEET = f"""
@page {{
    size: A4;
    margin: 11mm 12mm 13mm;
    @bottom-left {{ content: "Albertine | Fund factsheet"; color: #777; font: 7pt Arial, sans-serif; }}
    @bottom-right {{ content: "Page " counter(page) " of " counter(pages); color: #777; font: 7pt Arial, sans-serif; }}
}}
* {{ box-sizing: border-box; }}
body {{ margin: 0; color: #263238; font: 8pt/1.35 Arial, Helvetica, sans-serif; }}
header {{ display: flow-root; border-bottom: 2px solid {MAIN_COLOR}; padding-bottom: 2.5mm; margin-bottom: 3mm; }}
header img {{ float: right; width: 60mm; max-height: 24mm; object-fit: contain; object-position: right top; margin-right: -7mm; margin-top: -4mm; }}
.date {{ color: {GREY}; font-size: 7.5pt; text-transform: uppercase; letter-spacing: 0.5pt; }}
h1 {{ margin: 1mm 0; color: {DARK_LIGHT_BLUE}; font-size: 14pt; line-height: 1.2; }}
h2 {{ margin: 3mm 0 1.5mm; padding: 1mm 2.5mm; border-left: 3px solid {MAIN_COLOR};
      background: {SECONDARY_COLOR}; color: {DARK_LIGHT_BLUE}; font-size: 9.5pt; break-after: avoid; }}
h3 {{ margin: 0 0 1mm; color: {GREY}; font-size: 7pt; text-transform: uppercase; }}
p {{ margin: 0; }}
.objective {{ max-height: 11mm; overflow: hidden; }}
.row {{ display: flex; gap: 3mm; }}
.cell {{ flex: 1; min-width: 0; }}
.card {{ flex: 1; min-width: 0; background: {LIGHT_BLUE}; border-radius: 2mm; padding: 2mm 3mm; text-align: center; }}
.big {{ color: {DARK_LIGHT_BLUE}; font-size: 15pt; font-weight: bold; }}
.muted {{ color: {GREY}; }}
img.wide {{ display: block; width: 100%; }}
img.allocation {{ display: block; width: 100%; max-height: 66mm; object-fit: contain; }}
img.gauge, img.sri {{ display: block; width: 100%; max-width: 56mm; margin: 1mm auto 0; }}
.scale {{ color: {GREY}; font-size: 6pt; text-align: left; overflow: hidden; }}
.scale .r {{ float: right; }}
table {{ width: 100%; border-collapse: collapse; font-size: 7pt; break-inside: avoid; }}
th {{ padding: 1mm 1.5mm; border-bottom: 1.2pt solid {MAIN_COLOR}; color: {DARK_LIGHT_BLUE}; text-align: left; }}
td {{ padding: 0.9mm 1.5mm; border-bottom: 0.4pt solid #e2e3ee; }}
tbody tr:nth-child(even) td {{ background: #f7f8fb; }}
.numbers th:not(:first-child), .numbers td:not(:first-child),
.holdings th:last-child, .holdings td:last-child {{ text-align: right; }}
.holdings {{ table-layout: fixed; }}
.holdings th:first-child {{ width: 55%; }}
.holdings th:last-child {{ width: 14%; }}
.holdings td {{ white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
.page2 {{ break-before: page; }}
.page2 > h2:first-child {{ margin-top: 0; }}
.empty {{ color: {GREY}; }}
.notes {{ margin-top: 3mm; color: {GREY}; font-size: 6.5pt; }}
.disclaimer {{ margin-top: 2mm; padding-top: 2mm; border-top: 0.4pt solid #d5d9e2; color: #777; font-size: 6pt; text-align: justify; }}
"""
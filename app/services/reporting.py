
from weasyprint import HTML, CSS
from app.services.sample import performance_table




class FactSheet:
    def __init__(self):
        pass

    def generate_pdf(self):

        label = ["fund", "category", "index", "percentileRank"]
        index_name = performance_table["indexName"]
        category_name = performance_table["categoryName"]
        #performance table
        table_html = "<table border='1'><tr>"
        for col in performance_table["table"]["columnDefs"]:
            table_html += f"<th>{col}</th>"
        table_html += "</tr>"
        for row in performance_table["table"]["growth10KReturnData"]:
            if row["label"] in label:

                table_html += "<tr>"

                if row["label"] == "category":
                    table_html += f"<td>category<sup>1</sup></td>"
                elif row["label"] == "index":
                    table_html += f"<td>index<sup>2</sup></td>"
                else:
                    table_html += f"<td>{row['label']}</td>"

                
                for datum in row["datum"]:
                    if row["label"] != "percentileRank":
                        if datum is not None:
                            datum = round(float(datum), 2)
                        else:
                            datum = "-"
                    table_html += f"<td>{datum}</td>"
                table_html += "</tr>"
        table_html += "</table>"
        
        table_html += "<p><sup>1</sup> " + category_name + "</p>"
        table_html += "<p><sup>2</sup> " + index_name + "</p>"

        html_content = f"""<html><body> 
        <h1>IVO EM CORPORATE DEBT - PART R CAP EUR - UCITS</h1>
        <h2>Management Objective</h2>
        <p>The investment objective of the Sub-fund is to outperform the following benchmark index over the recommended investment period of three years: the EURIBOR 3-month rate.</p>
        <h2>Net Performance</h2>
        {table_html}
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

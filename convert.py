import csv

html = """
<!DOCTYPE html>
<html lang='tr'>
<head><title>Veri Seti</title>
<style>
body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background: #0a0f1c; color: #f3f4f6; padding: 2rem; }
table { border-collapse: collapse; width: 100%; max-width: 900px; margin: auto; background: rgba(255,255,255,0.05); }
th, td { border: 1px solid rgba(255,255,255,0.1); padding: 12px; text-align: left; }
th { background: #8b5cf6; color: white; position: sticky; top: 0; }
a { color: #ec4899; text-decoration: none; font-weight: bold; }
a:hover { text-decoration: underline; }
.container { text-align: center; margin-bottom: 2rem; }
</style>
</head>
<body>
<div class='container'>
    <h2>Öğrenci Sınav Notları (Veri Seti)</h2>
    <a href='index.html'>&larr; Portfolyoya Dön</a>
</div>
<table>
"""

with open('data.csv', 'r', encoding='utf-8') as f:
    reader = csv.reader(f)
    for i, row in enumerate(reader):
        if i == 0:
            html += "<tr>" + "".join(f"<th>{cell}</th>" for cell in row) + "</tr>\n"
        else:
            html += "<tr>" + "".join(f"<td>{cell}</td>" for cell in row) + "</tr>\n"

html += "</table></body></html>"

with open('data.html', 'w', encoding='utf-8') as f:
    f.write(html)

"""Auxiliares para montar o documento de acompanhamento.

Uso:
  from doc_helpers import *   # funções de HTML (tabelas, títulos, fichas)
  python doc_helpers.py widen <read_doc.json> [escala]   # gera os requests para alargar as tabelas

O HTML sai com tabelas de 640pt, fonte 10,5pt e margens internas de 6pt/8pt (padrão aprovado).
O Google Docs limita tabelas importadas de HTML a 468pt; por isso, depois de criar o Doc,
rode `widen` sobre a leitura do documento e envie o resultado em um update_doc.
"""
import sys, json

NAVY="#1F3A5F"; LIGHT="#EEF2F7"; GRID="#B8C4D6"; GRAY="#6B7280"; RED="#B42318"
FONT="font-family:Arial,sans-serif;"
TW="width:640pt;"

def th(t,w=None):
    ws=f"width:{w};" if w else ""
    return f'<td style="{FONT}{ws}background-color:{NAVY};color:#FFFFFF;font-weight:bold;font-size:10.5pt;border:1px solid {GRID};padding:6px 8px;vertical-align:middle;">{t}</td>'
def td(t,bold=False,bg=None,color=None):
    b="font-weight:bold;" if bold else ""; g=f"background-color:{bg};" if bg else ""; c=f"color:{color};" if color else ""
    return f'<td style="{FONT}{b}{g}{c}font-size:10.5pt;border:1px solid {GRID};padding:6px 8px;vertical-align:top;">{t}</td>'
def table(headers,rows,widths=None):
    o=[f'<table style="border-collapse:collapse;{TW}border:1px solid {GRID};">']
    o.append("<tr>"+"".join(th(h,widths[i] if widths else None) for i,h in enumerate(headers))+"</tr>")
    for r in rows: o.append("<tr>"+"".join(td(c) for c in r)+"</tr>")
    o.append("</table>"); return "\n".join(o)
def kv(rows,w1="26%"):
    o=[f'<table style="border-collapse:collapse;{TW}border:1px solid {GRID};">']
    for k,v in rows:
        o.append("<tr>"+f'<td style="{FONT}width:{w1};background-color:{LIGHT};font-weight:bold;font-size:10.5pt;border:1px solid {GRID};padding:6px 8px;vertical-align:top;">{k}</td>'+td(v)+"</tr>")
    o.append("</table>"); return "\n".join(o)
def h1(t): return f'<h1 style="{FONT}color:{NAVY};font-size:18pt;">{t}</h1>'
def h2(t): return f'<h2 style="{FONT}color:{NAVY};font-size:13pt;">{t}</h2>'
def h3(t): return f'<h3 style="{FONT}color:#374151;font-size:11pt;">{t}</h3>'
def p(t,small=False,italic=False):
    s="font-size:9.5pt;" if small else "font-size:10.5pt;"; i="font-style:italic;" if italic else ""
    return f'<p style="{FONT}{s}{i}">{t}</p>'
def ul(items): return f'<ul style="{FONT}font-size:10.5pt;">'+"".join(f"<li>{i}</li>" for i in items)+"</ul>"
def ol(items): return f'<ol style="{FONT}font-size:10.5pt;">'+"".join(f"<li>{i}</li>" for i in items)+"</ol>"
def red(t): return f'<span style="color:{RED};font-weight:bold;">{t}</span>'
def link(t,task_id): return f'<a href="https://app.clickup.com/t/{task_id}">{t}</a>'

def widen_requests(read_json_path, scale=640/468):
    """Gera os requests (largura 640pt, margem interna e fonte 10,5pt) para todas as tabelas."""
    d=json.load(open(read_json_path)); x=json.loads(d[0]['text'])['content']
    body=x['tabs'][0]['documentTab']['body']['content']; tab=x['tabs'][0]['tabProperties']['tabId']; reqs=[]
    for el in body:
        if 'table' not in el: continue
        t=el['table']; s=el['startIndex']; e=el['endIndex']
        for i,c in enumerate(t['tableStyle']['tableColumnProperties']):
            reqs.append({"updateTableColumnProperties":{"tableStartLocation":{"index":s,"tabId":tab},"columnIndices":[i],"tableColumnProperties":{"widthType":"FIXED_WIDTH","width":{"magnitude":round(c['width']['magnitude']*scale,1),"unit":"PT"}},"fields":"width,widthType"}})
        pad={"paddingTop":{"magnitude":6,"unit":"PT"},"paddingBottom":{"magnitude":6,"unit":"PT"},"paddingLeft":{"magnitude":8,"unit":"PT"},"paddingRight":{"magnitude":8,"unit":"PT"}}
        reqs.append({"updateTableCellStyle":{"tableStartLocation":{"index":s,"tabId":tab},"tableCellStyle":pad,"fields":"paddingTop,paddingBottom,paddingLeft,paddingRight"}})
        reqs.append({"updateTextStyle":{"range":{"startIndex":s,"endIndex":e,"tabId":tab},"textStyle":{"fontSize":{"magnitude":10.5,"unit":"PT"}},"fields":"fontSize"}})
    return x['revisionId'], reqs

if __name__=="__main__" and len(sys.argv)>=3 and sys.argv[1]=="widen":
    rev,reqs=widen_requests(sys.argv[2], float(sys.argv[3]) if len(sys.argv)>3 else 640/468)
    print("revisionId:",rev); print(json.dumps(reqs,separators=(',',':')))

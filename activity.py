from pathlib import Path
import json, os, math, urllib.request
def render(days):
    days=sorted(days)[-31:]
    assert len(days)==31
    top=max(4,math.ceil(max(n for d,n in days)/4)*4)
    svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 280" font-family="Arial,sans-serif" fill="white" text-anchor="middle"><rect x="1" y="1" width="958" height="278" rx="6" fill="black" stroke="#aaa"/>',f'<text x="480" y="35" font-size="19" font-weight="bold">Krish Kumar Gupta · Contributions</text>']
    for j in range(5):
        y=221-40*j
        svg.append(f'<path d="M52 {y}H925" stroke="#333"/><text x="30" y="{y+5}" font-size="14">{top*j//4}</text>')
    points=[]
    for i,(day,count) in enumerate(days):
        x=54+29*i
        y=221-160*count/top
        points.append(f'{x},{y:.2f}')
        svg.append(f'<circle cx="{x}" cy="{y}" r="4"><title>{day} · {count}</title></circle>')
        if i%5==0:
            svg.append(f'<text x="{x}" y="252" font-size="15">{day[5:]}</text>')
    svg.append('<polyline points="'+' '.join(points)+'" fill="none" stroke="white" stroke-width="2.4"/></svg>')
    Path('assets/activity.svg').write_text(''.join(svg))
if __name__=='__main__':
    query='query {user(login:"Me-coder2024"){contributionsCollection{contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}'
    req=urllib.request.Request('https://api.github.com/graphql',json.dumps(dict(query=query)).encode(),{'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Content-Type':'application/json'})
    weeks=json.load(urllib.request.urlopen(req,timeout=30))['data']['user']['contributionsCollection']['contributionCalendar']['weeks']
    render([(day['date'],day['contributionCount']) for w in weeks for day in w['contributionDays']])

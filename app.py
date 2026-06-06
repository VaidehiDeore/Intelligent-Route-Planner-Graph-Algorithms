from fastapi import FastAPI, UploadFile, File
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from pathlib import Path
from collections import defaultdict, deque
import csv, heapq, math, time, io

BASE = Path(__file__).parent
DATA = BASE / 'data' / 'sample_roads.csv'
STATIC = BASE / 'static'

app = FastAPI(title='Intelligent Route Planner')
app.mount('/static', StaticFiles(directory=STATIC), name='static')

class RouteReq(BaseModel):
    source: str
    destination: str
    mode: str = 'fastest'
    algorithm: str = 'dijkstra'
    traffic_multiplier: float = 1.0
    turn_penalty: float = 0.0
    avoid_tolls: bool = False

class GraphStore:
    def __init__(self):
        self.rows = []
        self.graph = defaultdict(list)
        self.load_csv(DATA.read_text())

    def load_csv(self, text: str):
        f = io.StringIO(text.strip())
        reader = csv.DictReader(f)
        rows=[]
        for row in reader:
            src = row.get('source') or row.get('u')
            dst = row.get('destination') or row.get('v')
            if not src or not dst: continue
            dist = float(row.get('distance_km') or row.get('distance') or row.get('distance_m',0))/ (1000 if row.get('distance_m') else 1)
            tm = float(row.get('time_min') or row.get('time') or max(1, dist*3))
            cost = float(row.get('cost') or row.get('toll') or 0)
            rows.append({'source':src.strip(),'destination':dst.strip(),'distance_km':round(dist,2),'time_min':round(tm,2),'cost':round(cost,2)})
        if not rows:
            raise ValueError('CSV must contain source,destination,distance_km,time_min,cost')
        self.rows = rows
        self.graph = defaultdict(list)
        for r in rows:
            self.graph[r['source']].append((r['destination'], r))
            self.graph[r['destination']].append((r['source'], {'source':r['destination'],'destination':r['source'],'distance_km':r['distance_km'],'time_min':r['time_min'],'cost':r['cost']}))

    @property
    def nodes(self):
        return sorted(self.graph.keys())

STORE = GraphStore()
HISTORY=[]

def edge_weight(edge, mode, traffic, turn, avoid):
    toll_penalty = 9999 if (avoid and edge['cost'] >= 20) else 0
    if mode == 'shortest': return edge['distance_km'] + toll_penalty
    if mode == 'cheapest': return edge['cost'] + toll_penalty
    if mode == 'eco': return edge['time_min']*traffic + edge['distance_km']*0.6 + edge['cost']*0.15 + turn + toll_penalty
    return edge['time_min']*traffic + turn + toll_penalty

def dijkstra(source, destination, mode, traffic, turn, avoid):
    start=time.perf_counter(); pq=[(0, source, [])]; best={source:0}; explored=0
    while pq:
        cost,node,path=heapq.heappop(pq); explored += 1
        if node == destination:
            return path+[node], cost, explored, round((time.perf_counter()-start)*1000,3)
        if cost > best.get(node, float('inf')): continue
        for nxt, edge in STORE.graph[node]:
            nc = cost + edge_weight(edge, mode, traffic, turn, avoid)
            if nc < best.get(nxt, float('inf')):
                best[nxt]=nc; heapq.heappush(pq,(nc,nxt,path+[node]))
    return [], float('inf'), explored, round((time.perf_counter()-start)*1000,3)

def astar(source, destination, mode, traffic, turn, avoid):
    # lightweight A*: uses alphabetical node index distance as a simple admissible-ish demo heuristic
    order={n:i for i,n in enumerate(STORE.nodes)}; start=time.perf_counter()
    def h(n): return abs(order.get(n,0)-order.get(destination,0))*0.2
    pq=[(h(source),0,source,[])]; best={source:0}; explored=0
    while pq:
        _,g,node,path=heapq.heappop(pq); explored += 1
        if node == destination:
            return path+[node], g, explored, round((time.perf_counter()-start)*1000,3)
        for nxt,edge in STORE.graph[node]:
            ng=g+edge_weight(edge, mode, traffic, turn, avoid)
            if ng < best.get(nxt,float('inf')):
                best[nxt]=ng; heapq.heappush(pq,(ng+h(nxt),ng,nxt,path+[node]))
    return [], float('inf'), explored, round((time.perf_counter()-start)*1000,3)

def totals(path, traffic=1.0):
    dist=tm=cost=0
    for a,b in zip(path,path[1:]):
        edge=next((e for n,e in STORE.graph[a] if n==b), None)
        if edge:
            dist += edge['distance_km']; tm += edge['time_min']*traffic; cost += edge['cost']
    return {'distance':round(dist,2),'eta':round(tm),'cost':round(cost,2),'stops':max(0,len(path)-2)}

def bfs(src):
    seen={src}; q=deque([src]); out=[]
    while q:
        n=q.popleft(); out.append(n)
        for nxt,_ in STORE.graph[n]:
            if nxt not in seen: seen.add(nxt); q.append(nxt)
    return out

def dfs(src):
    seen=set(); out=[]
    def walk(n):
        seen.add(n); out.append(n)
        for nxt,_ in STORE.graph[n]:
            if nxt not in seen: walk(nxt)
    walk(src); return out

def layout():
    nodes=STORE.nodes; count=len(nodes); cx=50; cy=48; r=34 if count>4 else 28
    return {n:{'x':round(cx+r*math.cos(2*math.pi*i/count),2),'y':round(cy+r*math.sin(2*math.pi*i/count),2)} for i,n in enumerate(nodes)}

@app.get('/')
def index(): return FileResponse(STATIC/'index.html')

@app.get('/api/graph')
def graph():
    return {'nodes': STORE.nodes, 'edges': STORE.rows, 'positions': layout(), 'history': HISTORY[-8:]}

@app.post('/api/upload')
async def upload(file: UploadFile = File(...)):
    try:
        text=(await file.read()).decode('utf-8')
        STORE.load_csv(text); HISTORY.clear()
        return {'ok':True,'nodes':len(STORE.nodes),'edges':len(STORE.rows),'message':'CSV loaded successfully'}
    except Exception as e:
        return JSONResponse({'ok':False,'message':str(e)}, status_code=400)

@app.post('/api/route')
def route(req: RouteReq):
    fn = astar if req.algorithm.lower().startswith('a') else dijkstra
    path, score, explored, ms = fn(req.source, req.destination, req.mode, req.traffic_multiplier, req.turn_penalty, req.avoid_tolls)
    if not path: return JSONResponse({'ok':False,'message':'No route found'}, status_code=404)
    total=totals(path, req.traffic_multiplier)
    alternatives=[]
    for mode in ['fastest','shortest','cheapest','eco']:
        p,_,ex,tmx = dijkstra(req.source, req.destination, mode, req.traffic_multiplier, req.turn_penalty, req.avoid_tolls)
        if p:
            alternatives.append({'mode':mode,'path':p,'nodesExplored':ex,'runtimeMs':tmx, **totals(p, req.traffic_multiplier)})
    result={'ok':True,'path':path,'algorithm':req.algorithm,'mode':req.mode,'nodesExplored':explored,'runtimeMs':ms, **total,'alternatives':alternatives,'bfs':bfs(req.source),'dfs':dfs(req.source)}
    HISTORY.append({'source':req.source,'destination':req.destination,'mode':req.mode,'path':' → '.join(path), **total})
    return result

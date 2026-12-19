from pathlib import Path
import csv, json
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from app.models import RoadAssessmentInput
from app.services.assessment import assess_road
from app.storage import all_records,get_record,save_record
app=FastAPI(title='SAFEWAY AI',description='Road-segment speed-suitability screening prototype',version='1.0.0')
STATIC=Path(__file__).parent/'static'
app.mount('/static',StaticFiles(directory=STATIC),name='static')
@app.get('/')
def home(): return FileResponse(STATIC/'index.html')
@app.get('/api/health')
def health(): return {'status':'ok','project':'SAFEWAY AI','version':'1.0.0'}
@app.get('/api/assessments')
def assessments(): return all_records()
@app.get('/api/assessments/{rid}')
def detail(rid):
    x=get_record(rid)
    if not x: raise HTTPException(404,'Assessment not found')
    return x
@app.post('/api/assessments',status_code=201)
def create(payload:RoadAssessmentInput):
    p=payload.model_dump(); return save_record(p,assess_road(p))
@app.get('/api/summary')
def summary():
    counts={'Lower screening concern':0,'Moderate screening concern':0,'High screening concern':0,'Very high screening concern':0}
    rows=all_records()
    for r in rows:
        c=r.get('result',{}).get('risk_category')
        if c in counts: counts[c]+=1
    return {'total_assessments':len(rows),'risk_counts':counts}

DATA_DIR=Path(__file__).resolve().parents[1]/'data'
@app.get('/api/pilot/segments')
def pilot_segments():
    with (DATA_DIR/'actual_pilot_segments.csv').open(encoding='utf-8',newline='') as f:
        return list(csv.DictReader(f))
@app.get('/api/pilot/traffic')
def pilot_traffic():
    with (DATA_DIR/'traffic_observations.csv').open(encoding='utf-8',newline='') as f:
        return list(csv.DictReader(f))
@app.get('/api/pilot/model-readiness')
def model_readiness():
    return json.loads((Path(__file__).resolve().parents[1]/'ml'/'model_evaluation.json').read_text(encoding='utf-8'))

import json
from datetime import datetime, timezone
from uuid import uuid4
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DB=ROOT/'data'/'assessments.json'; SAMPLE=ROOT/'data'/'sample_assessments.json'
def all_records():
    if not DB.exists():
        DB.parent.mkdir(exist_ok=True)
        DB.write_text(SAMPLE.read_text() if SAMPLE.exists() else '[]',encoding='utf-8')
    return json.loads(DB.read_text(encoding='utf-8'))
def get_record(rid): return next((x for x in all_records() if x['id']==rid),None)
def save_record(payload,result):
    rows=all_records(); item={'id':str(uuid4()),'created_at':datetime.now(timezone.utc).isoformat(),**payload,'result':result}
    rows.insert(0,item); DB.write_text(json.dumps(rows,indent=2),encoding='utf-8'); return item

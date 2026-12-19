from app.services.assessment import assess_road

def payload():
    return {'name':'Test road','district':'Test','road_type':'rural_highway','latitude':20.0,'longitude':85.0,'posted_speed_kmh':50,'curve':'straight','lane_width':'wide','roadside_activity':'low','vulnerable_user_exposure':'low','visibility':'good','surface':'good','weather':'clear','intersection_count_per_km':0,'notes':''}
def test_low_concern_baseline():
    r=assess_road(payload()); assert r['screening_score']==0 and r['risk_category']=='Lower screening concern'
def test_hazards_increase_score():
    p=payload();p.update(curve='sharp',lane_width='narrow',roadside_activity='high',vulnerable_user_exposure='high',visibility='poor',surface='poor',weather='fog',intersection_count_per_km=5,posted_speed_kmh=100)
    r=assess_road(p);assert r['screening_score']>0 and r['speed_limit_review_flag']
def test_score_capped():
    p=payload();p.update(curve='sharp',lane_width='narrow',roadside_activity='high',vulnerable_user_exposure='high',visibility='poor',surface='poor',weather='fog',intersection_count_per_km=50,posted_speed_kmh=120)
    assert assess_road(p)['screening_score']<=100
def test_disclaimer_present():
    assert 'does not determine a legal' in assess_road(payload())['disclaimer']

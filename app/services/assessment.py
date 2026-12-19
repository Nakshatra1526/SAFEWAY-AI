"""Illustrative screening heuristic, not an approved speed-setting method."""
def assess_road(p):
    score, reasons, actions = 0, [], []
    def add(points, reason=None, action=None):
        nonlocal score
        score += points
        if reason: reasons.append(reason)
        if action: actions.append(action)
    add({'straight':0,'gentle':8,'sharp':18}[p['curve']], 'Sharp curvature may reduce sight distance and vehicle stability.' if p['curve']=='sharp' else None, 'Arrange a qualified curve and sight-distance inspection.' if p['curve']=='sharp' else None)
    add({'wide':0,'standard':5,'narrow':12}[p['lane_width']], 'Narrow carriageway may reduce lateral clearance.' if p['lane_width']=='narrow' else None, 'Review lane width, edge protection and roadside clearance.' if p['lane_width']=='narrow' else None)
    lp={'low':0,'medium':7,'high':14}
    for key,label in [('roadside_activity','Roadside activity'),('vulnerable_user_exposure','Vulnerable road-user exposure')]:
        add(lp[p[key]], f"{label} is {p[key]}.", 'Review pedestrian/cyclist facilities, crossings and speed management.' if key=='vulnerable_user_exposure' and p[key]!='low' else None)
    add({'good':0,'moderate':7,'poor':15}[p['visibility']], f"Visibility is {p['visibility']}." if p['visibility']!='good' else None, 'Inspect sight lines, vegetation, lighting and warning-sign visibility.' if p['visibility']!='good' else None)
    add({'good':0,'fair':6,'poor':14}[p['surface']], f"Road surface condition is {p['surface']}." if p['surface']!='good' else None, 'Inspect surface defects, skid resistance and drainage.' if p['surface']!='good' else None)
    add({'clear':0,'rain':8,'fog':12}[p['weather']], f"Current weather input is {p['weather']}." if p['weather']!='clear' else None, 'Review temporary warnings and condition-specific speed management.' if p['weather']!='clear' else None)
    n=min(p['intersection_count_per_km']*2,12)
    add(n, f"{p['intersection_count_per_km']} reported intersection(s) per kilometre." if n else None, 'Review intersection control, approach visibility and warning signs.' if n else None)
    add(8 if p['posted_speed_kmh']>=80 else 4 if p['posted_speed_kmh']>=60 else 0, 'Posted speed is a material factor requiring context review.' if p['posted_speed_kmh']>=60 else None, 'Have the posted limit reviewed against applicable standards.' if p['posted_speed_kmh']>=60 else None)
    score=min(score,100)
    if score<20: category,priority='Lower screening concern','Routine'
    elif score<40: category,priority='Moderate screening concern','Planned review'
    elif score<65: category,priority='High screening concern','Priority review'
    else: category,priority='Very high screening concern','Urgent qualified review'
    if not reasons: reasons=['No elevated factors were selected in the submitted screening inputs.']
    if not actions: actions=['Continue routine inspection and verify inputs against field conditions.']
    return {'screening_score':score,'risk_category':category,'review_priority':priority,'reasons':reasons,'recommended_actions':list(dict.fromkeys(actions)),'posted_speed_kmh':p['posted_speed_kmh'],'speed_limit_review_flag':score>=40 or p['posted_speed_kmh']>=80,'disclaimer':'Screening result only. This prototype does not determine a legal or engineering-approved safe speed. Do not change posted limits based on this result. Decisions require qualified engineering assessment, field measurements, applicable Indian standards and approval by the competent road authority.'}

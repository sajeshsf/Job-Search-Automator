"""Rate recruiters out of 100 on how likely they are to help, and write their connection notes.

Reads $JSA_HOME/recruiters/recruiters.json (see recruiters.example.json) and prints one tab-separated row per person,
best first: rating, the six part scores, name, company, evidence, note. Change the points under "points" in that file.
Parts: visa 35, role match 25, location 20, leadership 10, openings 5, connection 5.
"""
import json,os,sys
MAX_NOTE=300   # LinkedIn's limit for a connection note

def band(n,steps):
    """steps: [[at least, points], ...] from high to low."""
    return next((p for least,p in steps if n>=least),0)

def visa(person,co,pt):
    """Points and the reason. An agency gets few points, because its client decides."""
    if co.get('agency'):
        n=co.get('filings',0)
        return (pt['agency_files_itself'],f'Agency; {n} H-1B filings of its own. The client decides.') if n>=10 else (pt['agency'],'Agency; the client decides on sponsorship.')
    if person['region']=='canada':
        n=co.get('talent_stream',0); b=band(n,pt['canada'])
        ev=f'Canada: {n} Global Talent Stream position{"s" if n>1 else ""} approved' if n else 'Canada: no work permit approvals found'
    else:
        n=co.get('filings',0); b=band(n,pt['us']); ev=f'{n:,} H-1B filings' if n else 'No H-1B filings found'
        if person.get('handles_transfers'): b=pt['us'][0][1]; ev+='; recruits H-1B transfers'
    if co.get('both_countries'): return b+pt['both_countries'],ev+'. Has teams in the US and Canada.'
    return b,ev+'.'

def rate(person,co,pt):
    """The six part scores, in order, and the visa evidence. co: the employer's record."""
    v,ev=visa(person,co,pt['visa'])
    role=pt['role'][person['role_match']]
    if person.get('near') or co.get('agency') and person['region']=='target': loc=pt['location']['fits']
    elif person['region']=='target': loc=pt['location']['fits' if co.get('region_job_fits') else 'region_only']
    else: loc=pt['location'][person['region']]
    lead=pt['leadership']['hires_leaders'] if person.get('hires_leaders') else pt['leadership']['some'] if person.get('runs_team') or co.get('leadership_opening') else pt['leadership']['none']
    openings=0 if co.get('agency') else band(co.get('matching_openings',0),pt['openings'])
    return (v,role,loc,lead,openings,pt['connection'][str(person['degree'])]),ev

def note(person,d):
    """A note to paste. It never mentions a visa, a salary or the rating."""
    if not person.get('opener'): return ''
    t=f"Hi {person['name'].split()[0]}, {person['opener']} {d['facts'][person['fact']]} {d['closing']} {d['sign_name']}"
    if len(t)>MAX_NOTE: raise ValueError(f"note for {person['name']} has {len(t)} characters, the limit is {MAX_NOTE}")
    return t

def table(d):
    out=[]
    for p in d['people']:
        parts,ev=rate(p,d['companies'][p['company']],d['points']); assert sum(parts)<=100,p['name']
        out.append((sum(parts),parts,p['name'],p['company'],ev,note(p,d)))
    return sorted(out,key=lambda r:(-r[0],-r[1][0],-r[1][1],r[2]))

if __name__=='__main__':
    path=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.environ.get('JSA_HOME','.'),'recruiters','recruiters.json')
    for t,parts,*rest in table(json.load(open(path))): print(t,*parts,*rest,sep='\t')

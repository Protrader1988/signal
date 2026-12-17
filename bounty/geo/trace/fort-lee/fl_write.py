import csv,json
R='/home/claude/signal/bounty/'
rows=list(csv.DictReader(open(R+'snapshot/fort-lee/parcels.csv')))
A=json.load(open('/tmp/maps/fl_assign.json'))
with open(R+'snapshot/fort-lee/traced_zoning.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['printkey','district_traced','trace_share','trace_mix','overlay_traced','trace_sheet'])
    for r in rows:
        pk=r['printkey']; a=A.get(pk)
        if not a: w.writerow([pk,'',0,'not on map','',1]); continue
        d,sh,mix,n=a
        mix2=mix if mix in ('wall','offmap') else ';'.join((x.split(':')[0]+' '+str(round(float(x.split(':')[1])*100))+'%') if ':' in x else x for x in mix.replace('HALO ','').split(';'))
        if mix=='wall': mix2='under map linework only (no readable map pixel)'
        if mix.startswith('HALO'): mix2='HALO (parcel under linework/label text; 6 px surround read) '+mix2
        mix2=mix2.replace('UNLAB','no district on map')
        w.writerow([pk, d if (d and sh>=0.8) else '', round(sh,3), mix2, '', 1])
print('ok')

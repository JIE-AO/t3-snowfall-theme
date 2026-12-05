#!/usr/bin/env python3
"""Build the distributable theme using independently drawn crystal networks.

SPDX-License-Identifier: GPL-3.0-only
Copyright (C) 2026 JIE-AO. Modified 2026-12-05.
The base palette derives from the Obsidian Prism T3 port; see NOTICE.
Python standard library only. No application code or external assets are used.
"""
from pathlib import Path
from urllib.parse import quote
import json, math, random
ROOT=Path(__file__).resolve().parent

def frost(size,seed,side):
    rng=random.Random(seed)
    bits=[f'<!-- SPDX-License-Identifier: GPL-3.0-only; Copyright (C) 2026 JIE-AO; modified 2026-12-05; see NOTICE. --><svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {size} {size}">', '<defs><radialGradient id="mist" cx="0" cy="0" r="100%"><stop stop-color="#d0e1f2" stop-opacity=".105"/><stop offset=".55" stop-color="#c5dbf0" stop-opacity=".025"/><stop offset="1" stop-color="#c5dbf0" stop-opacity="0"/></radialGradient><radialGradient id="rim" cx="0" cy="0" r="100%"><stop stop-color="#e6f2ff" stop-opacity=".35"/><stop offset="1" stop-color="#e6f2ff" stop-opacity="0"/></radialGradient></defs>']
    transform=f'translate({size} 0) scale(-1 1)' if side=='right' else f'translate(0 {size}) scale(1 -1)'
    bits += [f'<g transform="{transform}">',f'<rect width="{size}" height="{size}" fill="url(#mist)"/>']
    # Small, disconnected triangular ice facets; density decays away from the corner.
    nodes=[]
    for _ in range(56 if side=='right' else 22):
        angle=rng.uniform(0,math.pi/2); radius=size*rng.random()**1.45
        nodes.append((math.cos(angle)*radius,math.sin(angle)*radius))
    edges=set()
    for i,(x,y) in enumerate(nodes):
        near=sorted(range(len(nodes)),key=lambda j:(nodes[j][0]-x)**2+(nodes[j][1]-y)**2)
        for j in near[1:3]:
            xx,yy=nodes[j]; length=math.hypot(xx-x,yy-y)
            if 3<length<size*.18: edges.add(tuple(sorted((i,j))))
    for i,j in sorted(edges):
        x,y=nodes[i];xx,yy=nodes[j]; fade=max(0,1-math.hypot((x+xx)/2,(y+yy)/2)/size)
        bits.append(f'<path d="M{x:.1f} {y:.1f}L{xx:.1f} {yy:.1f}" fill="none" stroke="#d6e4ef" stroke-width=".45" opacity="{.04+.18*fade**2:.3f}"/>')
    # Tiny six-ray crystals along the rim, drawn directly rather than recursively.
    for _ in range(17 if side=='right' else 7):
        edge=rng.choice([0,1]); u=rng.uniform(10,size*.62)
        x,y=(u,rng.uniform(0,5)) if edge==0 else (rng.uniform(0,5),u)
        radius=rng.uniform(2,7)*(1-u/size*.55); phase=rng.random()*math.pi
        lines=[]
        for arm in range(6):
            angle=phase+arm*math.pi/3
            xx=x+math.cos(angle)*radius;yy=y+math.sin(angle)*radius
            lines.append(f'M{x:.1f} {y:.1f}L{xx:.1f} {yy:.1f}')
            for fork in [-1,1]:
                bx=x+math.cos(angle)*radius*.62;by=y+math.sin(angle)*radius*.62
                fx=bx+math.cos(angle+fork*.75)*radius*.28;fy=by+math.sin(angle+fork*.75)*radius*.28
                lines.append(f'M{bx:.1f} {by:.1f}L{fx:.1f} {fy:.1f}')
        bits.append(f'<path d="{"".join(lines)}" fill="none" stroke="#e2edf7" stroke-width=".48" opacity="{rng.uniform(.12,.3):.3f}"/>')
    for _ in range(220 if side=='right' else 64):
        angle=rng.uniform(0,math.pi/2); r=size*rng.random()**.9
        x=math.cos(angle)*r;y=math.sin(angle)*r
        opacity=rng.uniform(.07,.31)*(1-r/size)**.7
        bits.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rng.uniform(.22,.62):.2f}" fill="#e0ebf6" opacity="{opacity:.3f}"/>')
    bits.append(f'<path d="M{size} .5H20A19.5 19.5 0 0 0 .5 20V{size}" stroke="url(#rim)" fill="none" stroke-width=".8"/>')
    bits.append('</g></svg>')
    return ''.join(bits)

def main():
    data=json.loads((ROOT/'src/base-theme.json').read_text())
    for name,size,seed in [('right',164,31821),('left',66,72193)]:
        svg=frost(size,seed,name)
        (ROOT/f'assets/frost-{name}.svg').write_text(svg+'\n')
        data['css']=data['css'].replace(f'__FROST_{name.upper()}_URI__','data:image/svg+xml,'+quote(svg,safe=''))
    assert len(data['css'])<=100000
    assert '__FROST_' not in data['css']
    (ROOT/'snowfall.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    (ROOT/'snowfall.css').write_text(data['css'])
    print(f'Built snowfall.json ({len(data["css"]):,} CSS characters)')
if __name__=='__main__': main()

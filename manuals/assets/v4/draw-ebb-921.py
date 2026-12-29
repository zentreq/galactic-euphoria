from pathlib import Path
from html import escape
import math
P=Path(__file__).parent
ink='#172c38'; blue='#77c6e4'; panel='#e5f4fa'; grey='#343b40'; silver='#b9c6cc'; teal='#176f8f'
def text(s,x,y,size=17,weight=500,anchor='middle',fill=ink):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="DejaVu Sans, Arial, sans-serif" font-size="{size}" font-weight="{weight}" fill="{fill}">{escape(s)}</text>'
def rect(x,y,w,h,fill,stroke=ink,rx=9,sw=1.6):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def circle(x,y,r,fill,stroke=ink,sw=1.6):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def line(x,y,x2,y2,stroke=ink,sw=2):
    return f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round"/>'
def knob(x,y,value,label,number,small):
    out=circle(x,y,36,grey)+circle(x,y,29,'#24292c','#57636a',1)
    a=math.radians(-135+2.7*value); dx=math.sin(a);dy=-math.cos(a)
    out+=line(x+dx*18,y+dy*18,x+dx*28,y+dy*28,'#fff',3.3)
    out+=text(number+' · '+label,x,y-49,19,700)+text(small,x,y+58,16,500)
    return out
def foot(x,y,label,detail):
    return circle(x,y,22,silver)+circle(x,y,16,'#e7edf0')+text(label,x,y+45,18,700)+text(detail,x,y+65,14)
def svg(name,w,h,parts,desc):
    p=P/(name+'.svg')
    p.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{escape(desc)}</title>\n'+ '\n'.join(parts)+'\n</svg>\n')
def bank(name,texture):
    labels=[('Grain size','DECAY'),('Rate / mode','SELECTOR'),('Grain blend','MIX'),('Drive','TONE'),('Decay / feedback','LEND'),('Clock + crush','MOD')] if texture else [('Length','DECAY'),('Rate / mode','SELECTOR'),('Wet level','MIX'),('Loop level','TONE'),('Echo time','LEND'),('Cross','MOD')]
    vals=[34,50,0,0,50,0] if texture else [50,50,40,60,55,0]
    parts=[rect(20,16,720,486,blue,rx=15),rect(35,31,690,65,panel,rx=8),
        text('TEXTURE PAGE' if texture else 'PLAY PAGE',55,59,23,700,'start'),
        text('Hold right 0.6 s to return' if texture else 'Default after power-on',55,82,16,500,'start')]
    for i,((label,small),v) in enumerate(zip(labels,vals)):
        parts.append(knob([153,380,607][i%3],[175,312][i//3],v,label,str(i+1),small))
    parts+=[line(52,392,708,392,'#4184a0',1),foot(170,427,'Wet','tap · hold for freeze'),foot(590,427,'Capture','tap · hold for page')]
    parts+=[circle(380,425,10,'#da5453' if texture else '#8a949a'),text('red pulses' if texture else 'red = held loop',380,452,16,700),text('green = wet',380,475,14)]
    svg(name,760,518,parts,'EBB 921 '+('Texture control page' if texture else 'Play control page'))
bank('ebb-921-play',False);bank('ebb-921-texture',True)
# Two concise gesture sequences: each individual panel is legible on mobile.
def steps(name,title,rows):
    w=760;h=86+len(rows)*115
    parts=[rect(13,13,w-26,h-26,'#f3f9fc',rx=14),text(title,36,51,24,700,'start'),line(36,66,w-36,66,'#7fa6b6',1)]
    for i,(tag,label,detail,kind) in enumerate(rows):
        y=105+i*115
        parts += [circle(64,y,18,blue),text(str(i+1),64,y+6,19,700)]
        if kind=='switch':
            parts += [circle(148,y+12,26,silver),circle(148,y+12,18,'#e7edf0'),line(148,y-30,148,y-15,teal,3),
                f'<path d="M142 {y-20} L148 {y-13} L154 {y-20}" fill="none" stroke="{teal}" stroke-width="2.5"/>']
        elif kind=='knob':
            parts += [circle(148,y+10,26,grey),line(148,y-8,148,y+2,'#fff',3),f'<path d="M115 {y+1} A34 34 0 0 1 173 {y-15}" stroke="{teal}" stroke-width="2.7" fill="none"/><path d="M165 {y-16} L176 {y-12} L174 {y-23}" fill="none" stroke="{teal}" stroke-width="2.7"/>']
        else:
            parts += [f'<path d="M107 {y+10} l10 0 7 -20 9 44 12 -51 10 34 9 -10 15 0" fill="none" stroke="{teal}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>']
        parts += [text(tag,204,y-10,15,700,'start',teal),text(label,204,y+15,21,700,'start'),text(detail,204,y+41,16,500,'start')]
        if i<len(rows)-1: parts += [line(37,y+65,w-37,y+65,'#b7d0db',1)]
    svg(name,w,h,parts,title)
steps('ebb-921-freeze','Freeze a wet tail',[
('PLAY','Select Echo, Space or Haze','Wet on · play a note or chord','wave'),
('HOLD LEFT · 0.6 s','Latch the current wet sound','Green pulses; new input is gated','switch'),
('HOLD LEFT · 0.6 s','Return to live processing','Green steady when wet is enabled','switch')])
steps('ebb-921-grain','Turn a captured phrase into grains',[
('PLAY PAGE','Capture a short phrase','Tap right while the sound is present','wave'),
('HOLD RIGHT · 0.6 s','Open Texture page','Red pulses; the loop keeps playing','switch'),
('KNOB 3 · MIX','Pick up at 0%, then raise','Grain blend · try 85%','knob'),
('KNOB 1 · DECAY','Cross 34%, then adjust','Grain size · try 20%','knob'),
('HOLD RIGHT · 0.6 s','Return to Play page','Texture settings stay active','switch')])

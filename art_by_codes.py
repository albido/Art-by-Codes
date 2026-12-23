#!/usr/bin/env python3
"""ART by Codes: colorful and animated FIGlet text art for terminals."""
from __future__ import annotations
import argparse, os, shutil, sys, time
from pathlib import Path
from typing import Sequence
try:
    import pyfiglet
except ImportError:
    pyfiglet = None

RESET='\033[0m'; BOLD='\033[1m'; HIDE='\033[?25l'; SHOW='\033[?25h'; HOME='\033[H'
THEMES: dict[str, tuple[tuple[int,int,int],...]] = {
 'rainbow':((255,45,85),(255,150,40),(255,235,60),(40,220,120),(40,170,255),(145,80,255),(255,45,190)),
 'neon':((0,255,220),(0,150,255),(125,70,255),(255,45,210)),
 'ocean':((0,45,100),(0,125,190),(0,220,220),(120,255,240)),
 'sunset':((95,35,150),(220,55,100),(255,125,55),(255,220,90)),
 'forest':((0,55,45),(0,130,75),(80,210,100),(210,255,120)),
 'fire':((100,0,0),(220,20,0),(255,100,0),(255,230,60)),
 'ice':((20,45,120),(30,130,220),(100,220,255),(230,255,255)),
 'synthwave':((255,0,130),(130,30,255),(40,70,255),(0,240,255)),
 'toxic':((30,70,20),(90,200,0),(210,255,0),(80,255,140)),
 'cotton-candy':((255,140,200),(190,130,255),(120,210,255),(255,190,230)),
 'gold':((100,55,0),(200,130,15),(255,220,90),(255,250,190)),
 'monochrome':((70,70,85),(150,155,170),(245,245,255)),
}
COLORS={'white':(245,245,245),'red':(255,55,70),'green':(60,230,120),'blue':(70,145,255),'yellow':(255,225,70),'magenta':(255,70,220),'cyan':(40,230,255),'orange':(255,145,45),'purple':(175,100,255),'pink':(255,125,190),'lime':(170,255,55),'gold':(255,205,75),'teal':(30,190,170),'coral':(255,115,105)}

def terminal_width(requested: int|None)->int:
    width=requested if requested is not None else max(20,shutil.get_terminal_size(fallback=(80,24)).columns-4)
    if not 20<=width<=300: raise ValueError('Width must be between 20 and 300 columns.')
    return width

def mix(a:Sequence[int],b:Sequence[int],t:float)->tuple[int,int,int]:
    return tuple(round(x+(y-x)*t) for x,y in zip(a,b))  # type: ignore[return-value]

def sample(stops:Sequence[tuple[int,int,int]],p:float)->tuple[int,int,int]:
    q=(p%1.0)*len(stops); i=int(q)
    return mix(stops[i%len(stops)],stops[(i+1)%len(stops)],q-int(q))

def colorize(art:str,theme:str,phase:float=0.0,bold:bool=False)->str:
    lines=art.splitlines(); width=max((len(x) for x in lines),default=1); stops=THEMES[theme]; out=[]
    for row,line in enumerate(lines):
        chars=[]
        for col,ch in enumerate(line):
            if ch.isspace(): chars.append(ch); continue
            r,g,b=sample(stops,col/max(width,1)+phase+row*.018)
            chars.append(f"{BOLD if bold else ''}\033[38;2;{r};{g};{b}m{ch}{RESET}")
        out.append(''.join(chars))
    return '\n'.join(out)

def render(text:str,font:str,width:int)->str:
    if pyfiglet is None: raise RuntimeError('Missing dependency. Install with: python -m pip install pyfiglet')
    try: return pyfiglet.Figlet(font=font,width=width).renderText(text).rstrip('\n')
    except (pyfiglet.FontNotFound,ValueError) as exc: raise ValueError(f"Cannot render with font '{font}': {exc}") from None

def animate(art:str,theme:str,fps:int,speed:float,duration:float|None,bold:bool)->int:
    if not sys.stdout.isatty(): print('Animated mode requires an interactive terminal.',file=sys.stderr); return 2
    start=time.monotonic(); phase=0.0; frame=0; delay=1.0/fps
    try:
        sys.stdout.write(HIDE)
        while duration is None or time.monotonic()-start<duration:
            sys.stdout.write(HOME+colorize(art,theme,phase,bold)+RESET); sys.stdout.flush()
            frame+=1; phase=(phase+speed/fps)%1.0
            time.sleep(max(0.0,start+frame*delay-time.monotonic()))
    except KeyboardInterrupt: pass
    finally: sys.stdout.write(RESET+SHOW+'\n'); sys.stdout.flush()
    return 0

def main(argv:list[str]|None=None)->int:
    p=argparse.ArgumentParser(prog='art-by-codes', description='ART by Codes — colorful terminal text art with optional animated gradients.')
    p.add_argument('text',nargs='*'); p.add_argument('--font',default='standard'); p.add_argument('--width',type=int)
    g=p.add_mutually_exclusive_group(); g.add_argument('--theme',choices=sorted(THEMES)); g.add_argument('--color',choices=sorted(COLORS))
    p.add_argument('--animate',action='store_true',help='Animate the gradient; Ctrl+C stops it.')
    p.add_argument('--speed',type=float,default=.35); p.add_argument('--fps',type=int,default=20); p.add_argument('--duration',type=float)
    p.add_argument('--bold',action='store_true'); p.add_argument('--no-color',action='store_true'); p.add_argument('--force-color',action='store_true')
    p.add_argument('--output','-o'); p.add_argument('--list-fonts',action='store_true'); p.add_argument('--list-themes',action='store_true'); p.add_argument('--list-colors',action='store_true')
    a=p.parse_args(argv)
    if a.list_themes: print('\n'.join(sorted(THEMES))); return 0
    if a.list_colors: print('\n'.join(sorted(COLORS))); return 0
    if a.list_fonts:
        if pyfiglet is None: print('Dependency missing. Run: python -m pip install pyfiglet',file=sys.stderr); return 1
        print('\n'.join(pyfiglet.FigletFont.getFonts())); return 0
    if pyfiglet is None: print('Dependency missing. Run: python -m pip install pyfiglet',file=sys.stderr); return 1
    if not 1<=a.fps<=60: p.error('--fps must be between 1 and 60')
    if not .05<=a.speed<=5: p.error('--speed must be between 0.05 and 5')
    if a.duration is not None and a.duration<=0: p.error('--duration must be greater than zero')
    if a.animate and a.color: p.error('--animate uses --theme, not --color')
    if a.animate and a.no_color: p.error('--animate cannot be combined with --no-color')
    text=' '.join(a.text).strip()
    if not text:
        try: text=input('ART by Codes > Enter text: ').strip()
        except (EOFError,KeyboardInterrupt): print('\nCancelled.'); return 130
    if not text: p.error('text cannot be empty')
    try: art=render(text,a.font,terminal_width(a.width))
    except (RuntimeError,ValueError) as exc: print(f'Error: {exc}',file=sys.stderr); return 2
    if a.output:
        try: Path(a.output).write_text(art+'\n',encoding='utf-8')
        except OSError as exc: print(f'Cannot save output: {exc}',file=sys.stderr); return 3
    color_ok=(sys.stdout.isatty() and 'NO_COLOR' not in os.environ) or a.force_color
    if a.animate:
        if not color_ok: print('Color output unavailable; use a true-color terminal or --force-color.',file=sys.stderr); return 2
        return animate(art,a.theme or 'rainbow',a.fps,a.speed,a.duration,a.bold)
    if color_ok and not a.no_color:
        if a.theme: art=colorize(art,a.theme,bold=a.bold)
        elif a.color:
            r,g,b=COLORS[a.color]; art=f"{BOLD if a.bold else ''}\033[38;2;{r};{g};{b}m{art}{RESET}"
        elif a.bold: art=BOLD+art+RESET
    print(art)
    if a.output: print(f'\nSaved plain ASCII art to {a.output}')
    return 0

if __name__=='__main__': raise SystemExit(main())
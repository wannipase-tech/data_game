def get_scene_svg(si, zi, pr, bg, fl, zones):
    lt, gt = chr(60), chr(62)
    xs = [130, 340, 550]
    defs = (
        f'{lt}defs{gt}'
        f'{lt}linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"{gt}{lt}stop offset="0%" stop-color="{bg}"/{gt}{lt}stop offset="100%" stop-color="#e2e8f0"/{gt}{lt}/linearGradient{gt}'
        f'{lt}linearGradient id="floor" x1="0" y1="0" x2="0" y2="1"{gt}{lt}stop offset="0%" stop-color="{fl}"/{gt}{lt}stop offset="100%" stop-color="#94a3b8"/{gt}{lt}/linearGradient{gt}'
        f'{lt}/defs{gt}'
    )
    env = f'{lt}rect width="680" height="230" fill="url(#wall)"/{gt}{lt}rect y="230" width="680" height="65" fill="url(#floor)"/{gt}'
    art = ""
    for i in range(3):
        cx, ok = xs[i], pr[si][i] >= 4
        art += draw_detail(si, i, cx, ok, lt, gt)
        badge_bg = "#dcfce7" if ok else "#fee2e2"
        badge_bd = "#16a34a" if ok else "#dc2626"
        txt_c = "#166534" if ok else "#991b1b"
        art += f'{lt}rect x="{cx-65}" y="252" width="130" height="24" rx="12" fill="{badge_bg}" stroke="{badge_bd}" stroke-width="1.5"/{gt}'
        art += f'{lt}text x="{cx}" y="268" fill="{txt_c}" font-size="11.5" font-weight="bold" text-anchor="middle"{gt}{zones[i][0]}{lt}/text{gt}'
    px = xs[zi]
    p_col = "#16a34a" if pr[si][zi] >= 4 else "#dc2626"
    pointer = f'{lt}polygon points="{px},82 {px-10},65 {px+10},65" fill="{p_col}"/{gt}{lt}rect x="{px-75}" y="39" width="150" height="26" rx="13" fill="#ffffff" stroke="{p_col}" stroke-width="2"/{gt}{lt}text x="{px}" y="56" fill="#0f172a" font-size="11" font-weight="bold" text-anchor="middle"{gt}🔍 จุดที่กำลังตรวจสอบ{lt}/text{gt}'
    return f'{lt}svg viewBox="0 0 680 295" style="width:100%;border-radius:14px;border:1px solid #cbd5e1;"{gt}{defs}{env}{art}{pointer}{lt}/svg{gt}'

def draw_pest(kind, cx, cy, lt, gt):
    if kind == "fly":
        return (
            f'{lt}g{gt}{lt}animateTransform attributeName="transform" type="translate" values="0,0;10,-8;-10,-10;0,0" dur="2s" repeatCount="indefinite"/{gt}'
            f'{lt}ellipse cx="{cx-4}" cy="{cy-7}" rx="9" ry="4.5" fill="#e2e8f0" stroke="#94a3b8" stroke-width="1" transform="rotate(-25 {cx-4} {cy-7})"/{gt}'
            f'{lt}ellipse cx="{cx-4}" cy="{cy+7}" rx="9" ry="4.5" fill="#e2e8f0" stroke="#94a3b8" stroke-width="1" transform="rotate(25 {cx-4} {cy+7})"/{gt}'
            f'{lt}ellipse cx="{cx}" cy="{cy}" rx="10" ry="5.5" fill="#1e293b"/{gt}'
            f'{lt}circle cx="{cx+9}" cy="{cy-2.5}" r="3" fill="#dc2626"/{gt}{lt}circle cx="{cx+9}" cy="{cy+2.5}" r="3" fill="#dc2626"/{gt}{lt}/g{gt}'
        )
    if kind == "rat":
        return (
            f'{lt}g{gt}{lt}animateTransform attributeName="transform" type="translate" values="0,0;-16,0;0,0" dur="3s" repeatCount="indefinite"/{gt}'
            f'{lt}path d="M{cx+20} {cy} Q{cx+50} {cy-14} {cx+62} {cy+3}" stroke="#f472b6" stroke-width="3.5" fill="none"/{gt}'
            f'{lt}ellipse cx="{cx}" cy="{cy}" rx="25" ry="13" fill="#475569"/{gt}'
            f'{lt}circle cx="{cx-21}" cy="{cy-2}" r="9.5" fill="#475569"/{gt}{lt}circle cx="{cx-15}" cy="{cy-12}" r="6" fill="#94a3b8"/{gt}'
            f'{lt}circle cx="{cx-30}" cy="{cy-1}" r="3" fill="#f472b6"/{gt}{lt}circle cx="{cx-24}" cy="{cy-5}" r="2" fill="#000"/{gt}'
            f'{lt}line x1="{cx-27}" y1="{cy-1}" x2="{cx-40}" y2="{cy-6}" stroke="#cbd5e1" stroke-width="1"/{gt}'
            f'{lt}line x1="{cx-27}" y1="{cy+1}" x2="{cx-40}" y2="{cy+5}" stroke="#cbd5e1" stroke-width="1"/{gt}{lt}/g{gt}'
        )
    if kind == "roach":
        return (
            f'{lt}g{gt}{lt}animateTransform attributeName="transform" type="translate" values="0,0;28,0;0,0" dur="2.5s" repeatCount="indefinite"/{gt}'
            f'{lt}ellipse cx="{cx}" cy="{cy}" rx="15" ry="7" fill="#7c2d12"/{gt}{lt}circle cx="{cx+14}" cy="{cy}" r="4.5" fill="#451a03"/{gt}'
            f'{lt}path d="M{cx+17} {cy-2} Q{cx+34} {cy-14} {cx+42} {cy-11} M{cx+17} {cy+2} Q{cx+34} {cy+14} {cx+42} {cy+11}" stroke="#7c2d12" stroke-width="1.5" fill="none"/{gt}'
            f'{lt}line x1="{cx-8}" y1="{cy-7}" x2="{cx-13}" y2="{cy-13}" stroke="#451a03" stroke-width="1.5"/{gt}'
            f'{lt}line x1="{cx}" y1="{cy-7}" x2="{cx}" y2="{cy-14}" stroke="#451a03" stroke-width="1.5"/{gt}'
            f'{lt}line x1="{cx+8}" y1="{cy-7}" x2="{cx+13}" y2="{cy-13}" stroke="#451a03" stroke-width="1.5"/{gt}'
            f'{lt}line x1="{cx-8}" y1="{cy+7}" x2="{cx-13}" y2="{cy+13}" stroke="#451a03" stroke-width="1.5"/{gt}'
            f'{lt}line x1="{cx}" y1="{cy+7}" x2="{cx}" y2="{cy+14}" stroke="#451a03" stroke-width="1.5"/{gt}'
            f'{lt}line x1="{cx+8}" y1="{cy+7}" x2="{cx+13}" y2="{cy+13}" stroke="#451a03" stroke-width="1.5"/{gt}{lt}/g{gt}'
        )
    return ""
def draw_pest2(kind, cx, cy, lt, gt):
    if kind == "mosq":
        return (
            f'{lt}g{gt}{lt}animateTransform attributeName="transform" type="translate" values="0,0;10,-12;-10,-8;0,0" dur="1.9s" repeatCount="indefinite"/{gt}'
            f'{lt}ellipse cx="{cx}" cy="{cy}" rx="12" ry="3.5" fill="#0f172a"/{gt}'
            f'{lt}ellipse cx="{cx-2}" cy="{cy-7}" rx="10" ry="3.5" fill="#e2e8f0" stroke="#64748b" stroke-width="1"/{gt}'
            f'{lt}line x1="{cx+12}" y1="{cy}" x2="{cx+22}" y2="{cy+2}" stroke="#0f172a" stroke-width="1.5"/{gt}'
            f'{lt}path d="M{cx-6} {cy+3} L{cx-18} {cy+16} M{cx} {cy+3} L{cx-4} {cy+18} M{cx+6} {cy+3} L{cx+16} {cy+16}" stroke="#0f172a" stroke-width="1.5" stroke-dasharray="3,2" fill="none"/{gt}{lt}/g{gt}'
        )
    if kind == "termite":
        return (
            f'{lt}g{gt}{lt}animateTransform attributeName="transform" type="translate" values="0,0;0,-12;0,0" dur="2.5s" repeatCount="indefinite"/{gt}'
            f'{lt}ellipse cx="{cx}" cy="{cy+6}" rx="6" ry="9" fill="#fef3c7" stroke="#b45309" stroke-width="1.5"/{gt}'
            f'{lt}circle cx="{cx}" cy="{cy-5}" r="4.5" fill="#d97706"/{gt}'
            f'{lt}path d="M{cx-2} {cy-9} L{cx-5} {cy-15} M{cx+2} {cy-9} L{cx+5} {cy-15}" stroke="#92400e" stroke-width="1.5"/{gt}{lt}/g{gt}'
        )
    if kind == "bedbug":
        return (
            f'{lt}g{gt}{lt}animateTransform attributeName="transform" type="translate" values="0,0;16,0;0,0" dur="2.6s" repeatCount="indefinite"/{gt}'
            f'{lt}ellipse cx="{cx}" cy="{cy}" rx="11" ry="8" fill="#991b1b" stroke="#450a0a" stroke-width="1.5"/{gt}'
            f'{lt}line x1="{cx-6}" y1="{cy-6}" x2="{cx-6}" y2="{cy+6}" stroke="#fca5a5" stroke-width="1"/{gt}'
            f'{lt}line x1="{cx}" y1="{cy-7}" x2="{cx}" y2="{cy+7}" stroke="#fca5a5" stroke-width="1"/{gt}'
            f'{lt}line x1="{cx+5}" y1="{cy-6}" x2="{cx+5}" y2="{cy+6}" stroke="#fca5a5" stroke-width="1"/{gt}'
            f'{lt}circle cx="{cx+12}" cy="{cy}" r="3.5" fill="#7f1d1d"/{gt}'
            f'{lt}line x1="{cx-5}" y1="{cy-8}" x2="{cx-9}" y2="{cy-13}" stroke="#450a0a" stroke-width="1.5"/{gt}'
            f'{lt}line x1="{cx+5}" y1="{cy-8}" x2="{cx+9}" y2="{cy-13}" stroke="#450a0a" stroke-width="1.5"/{gt}'
            f'{lt}line x1="{cx-5}" y1="{cy+8}" x2="{cx-9}" y2="{cy+13}" stroke="#450a0a" stroke-width="1.5"/{gt}'
            f'{lt}line x1="{cx+5}" y1="{cy+8}" x2="{cx+9}" y2="{cy+13}" stroke="#450a0a" stroke-width="1.5"/{gt}{lt}/g{gt}'
        )
    if kind == "flea":
        return (
            f'{lt}g{gt}{lt}animateTransform attributeName="transform" type="translate" values="0,0;8,-22;16,0;8,-22;0,0" dur="1.5s" repeatCount="indefinite"/{gt}'
            f'{lt}ellipse cx="{cx}" cy="{cy}" rx="6" ry="9" fill="#78350f" transform="rotate(25 {cx} {cy})"/{gt}'
            f'{lt}path d="M{cx-2} {cy+7} L{cx-9} {cy+15} L{cx-3} {cy+18} M{cx+3} {cy+6} L{cx+9} {cy+14}" stroke="#451a03" stroke-width="1.5" fill="none"/{gt}{lt}/g{gt}'
        )
    if kind == "ant":
        return (
            f'{lt}g{gt}{lt}animateTransform attributeName="transform" type="translate" values="0,0;22,0;0,0" dur="2.2s" repeatCount="indefinite"/{gt}'
            f'{lt}circle cx="{cx-9}" cy="{cy}" r="4.5" fill="#b91c1c"/{gt}{lt}circle cx="{cx}" cy="{cy}" r="3" fill="#dc2626"/{gt}{lt}circle cx="{cx+7}" cy="{cy}" r="3.5" fill="#991b1b"/{gt}'
            f'{lt}path d="M{cx+10} {cy-2} L{cx+15} {cy-7} M{cx+10} {cy+2} L{cx+15} {cy+7}" stroke="#7f1d1d" stroke-width="1.2"/{gt}'
            f'{lt}line x1="{cx-2}" y1="{cy-3}" x2="{cx-5}" y2="{cy-8}" stroke="#7f1d1d" stroke-width="1.2"/{gt}'
            f'{lt}line x1="{cx+2}" y1="{cy-3}" x2="{cx+5}" y2="{cy-8}" stroke="#7f1d1d" stroke-width="1.2"/{gt}'
            f'{lt}line x1="{cx-2}" y1="{cy+3}" x2="{cx-5}" y2="{cy+8}" stroke="#7f1d1d" stroke-width="1.2"/{gt}'
            f'{lt}line x1="{cx+2}" y1="{cy+3}" x2="{cx+5}" y2="{cy+8}" stroke="#7f1d1d" stroke-width="1.2"/{gt}{lt}/g{gt}'
        )
    return (
        f'{lt}g{gt}{lt}animateTransform attributeName="transform" type="translate" values="0,0;10,0;0,0" dur="3s" repeatCount="indefinite"/{gt}'
        f'{lt}ellipse cx="{cx}" cy="{cy}" rx="10" ry="13" fill="#3f3f46" stroke="#18181b" stroke-width="1.5"/{gt}'
        f'{lt}circle cx="{cx}" cy="{cy-14}" r="3.5" fill="#18181b"/{gt}'
        f'{lt}path d="M{cx-9} {cy-8} L{cx-18} {cy-14} M{cx-10} {cy-2} L{cx-20} {cy-4} M{cx-10} {cy+4} L{cx-20} {cy+6} M{cx-8} {cy+10} L{cx-16} {cy+16}" stroke="#18181b" stroke-width="1.8"/{gt}'
        f'{lt}path d="M{cx+9} {cy-8} L{cx+18} {cy-14} M{cx+10} {cy-2} L{cx+20} {cy-4} M{cx+10} {cy+4} L{cx+20} {cy+6} M{cx+8} {cy+10} L{cx+16} {cy+16}" stroke="#18181b" stroke-width="1.8"/{gt}{lt}/g{gt}'
    )
def draw_detail(si, i, cx, ok, lt, gt):
    s = f'{lt}ellipse cx="{cx}" cy="242" rx="52" ry="8" fill="#000000" opacity="0.15"/{gt}'
    if si == 0 and i == 0:
        s += f'{lt}polygon points="{cx-36},150 {cx+36},150 {cx+28},240 {cx-28},240" fill="#2563eb" stroke="#1e40af" stroke-width="2"/{gt}'
        if ok: s += f'{lt}rect x="{cx-40}" y="140" width="80" height="10" rx="5" fill="#1d4ed8"/{gt}'
        else: s += f'{lt}ellipse cx="{cx}" cy="150" rx="34" ry="9" fill="#eab308"/{gt}{lt}rect x="{cx-78}" y="138" width="76" height="9" rx="4" fill="#1d4ed8" transform="rotate(-28 {cx-40} 142)"/{gt}' + draw_pest("fly", cx, 118, lt, gt)
    elif si == 0 and i == 1:
        y1, y2 = (155, 105) if ok else (172, 122)
        s += f'{lt}rect x="{cx-44}" y="{y1}" width="88" height="68" fill="#d97706" stroke="#92400e" stroke-width="2"/{gt}{lt}rect x="{cx-32}" y="{y2}" width="64" height="50" fill="#f59e0b" stroke="#92400e" stroke-width="2"/{gt}'
        if ok: s += f'{lt}rect x="{cx-50}" y="223" width="100" height="17" fill="#64748b"/{gt}'
        else: s += draw_pest("rat", cx - 10, 232, lt, gt)
    elif si == 0 and i == 2:
        s += f'{lt}rect x="{cx-62}" y="155" width="124" height="42" fill="#e2e8f0" stroke="#64748b" stroke-width="2"/{gt}{lt}rect x="{cx-56}" y="197" width="8" height="43" fill="#94a3b8"/{gt}{lt}rect x="{cx+48}" y="197" width="8" height="43" fill="#94a3b8"/{gt}{lt}path d="M{cx} 155 L{cx} 118 Q{cx} 105 {cx+16} 105 L{cx+20} 113" stroke="#475569" stroke-width="5" fill="none"/{gt}'
        if not ok: s += f'{lt}rect x="{cx-56}" y="172" width="112" height="20" fill="#84cc16" opacity="0.45"/{gt}' + draw_pest("roach", cx - 20, 166, lt, gt)
    elif si == 1:
        if i == 0:
            s += f'{lt}ellipse cx="{cx}" cy="215" rx="48" ry="26" fill="#1e293b" stroke="#0f172a" stroke-width="4"/{gt}{lt}ellipse cx="{cx}" cy="215" rx="24" ry="12" fill="{"#86efac" if ok else "#0284c7"}"/{gt}'
            if not ok: s += draw_pest2("mosq", cx, 165, lt, gt)
        elif i == 1:
            s += f'{lt}rect x="{cx-62}" y="200" width="124" height="40" rx="6" fill="#64748b"/{gt}{lt}rect x="{cx-56}" y="208" width="112" height="26" fill="{"#38bdf8" if ok else "#3f6212"}"/{gt}'
            if not ok: s += draw_pest2("mosq", cx, 165, lt, gt)
        else:
            s += f'{lt}rect x="{cx-48}" y="205" width="96" height="20" rx="4" fill="#92400e"/{gt}{lt}rect x="{cx-38}" y="185" width="80" height="20" rx="4" fill="#b45309"/{gt}'
            if not ok: s += f'{lt}path d="M{cx-12} 240 L{cx-6} 195" stroke="#d97706" stroke-width="6"/{gt}' + draw_pest2("termite", cx + 14, 215, lt, gt)
    elif si == 2:
        if i == 0:
            s += f'{lt}rect x="{cx-58}" y="180" width="116" height="55" rx="6" fill="#ffffff" stroke="{"#16a34a" if ok else "#94a3b8"}" stroke-width="2"/{gt}{lt}rect x="{cx-50}" y="186" width="36" height="18" rx="4" fill="#e2e8f0"/{gt}'
            if not ok: s += draw_pest2("bedbug", cx, 210, lt, gt)
        elif i == 1:
            s += f'{lt}ellipse cx="{cx}" cy="225" rx="60" ry="20" fill="{"#fed7aa" if ok else "#fb923c"}" stroke="#ea580c" stroke-width="2"/{gt}'
            if not ok: s += draw_pest2("flea", cx - 10, 215, lt, gt)
        else:
            s += f'{lt}rect x="{cx-42}" y="145" width="84" height="95" fill="#fde68a" stroke="#d97706" stroke-width="2"/{gt}{lt}line x1="{cx}" y1="145" x2="{cx}" y2="240" stroke="#d97706" stroke-width="2"/{gt}'
            if not ok: s += draw_pest2("ant", cx - 15, 244, lt, gt)
    else:
        if i == 0:
            s += f'{lt}rect x="{cx-55}" y="165" width="110" height="75" fill="none" stroke="{"#16a34a" if ok else "#92400e"}" stroke-width="5"/{gt}{lt}line x1="{cx-18}" y1="165" x2="{cx-18}" y2="240" stroke="#92400e" stroke-width="4"/{gt}{lt}line x1="{cx+18}" y1="165" x2="{cx+18}" y2="240" stroke="#92400e" stroke-width="4"/{gt}'
            if not ok: s += draw_pest2("tick", cx, 205, lt, gt)
        elif i == 1:
            s += f'{lt}path d="M{cx-48} 240 Q{cx} {"222" if ok else "175"} {cx+48} 240 Z" fill="{"#84cc16" if ok else "#713f12"}"/{gt}'
            if not ok: s += draw_pest("fly", cx, 155, lt, gt)
        else:
            s += f'{lt}ellipse cx="{cx}" cy="218" rx="48" ry="26" fill="{"#a8a29e" if ok else "#57534e"}"/{gt}{lt}ellipse cx="{cx}" cy="222" rx="20" ry="13" fill="#1c1917"/{gt}'
            if not ok: s += draw_pest2("mosq", cx, 168, lt, gt)
    return s

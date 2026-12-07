def get_scene_svg(si, zi, pr, bg, fl, zones):
    lt, gt = chr(60), chr(62)
    xs = [130, 340, 550]
    defs = (
        f'{lt}defs{gt}'
        f'{lt}linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"{gt}{lt}stop offset="0%" stop-color="{bg}"/{gt}{lt}stop offset="100%" stop-color="#e2e8f0"/{gt}{lt}/linearGradient{gt}'
        f'{lt}linearGradient id="floor" x1="0" y1="0" x2="0" y2="1"{gt}{lt}stop offset="0%" stop-color="{fl}"/{gt}{lt}stop offset="100%" stop-color="#94a3b8"/{gt}{lt}/linearGradient{gt}'
        f'{lt}pattern id="tile" width="30" height="30" patternUnits="userSpaceOnUse"{gt}{lt}path d="M 30 0 L 0 0 0 30" fill="none" stroke="#cbd5e1" stroke-width="0.8" opacity="0.5"/{gt}{lt}/pattern{gt}'
        f'{lt}/defs{gt}'
    )
    env = f'{lt}rect width="680" height="230" fill="url(#wall)"/{gt}{lt}rect width="680" height="230" fill="url(#tile)"/{gt}{lt}rect y="230" width="680" height="65" fill="url(#floor)"/{gt}'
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
    pointer = f'{lt}polygon points="{px},85 {px-10},68 {px+10},68" fill="{p_col}"/{gt}{lt}rect x="{px-75}" y="42" width="150" height="26" rx="13" fill="#ffffff" stroke="{p_col}" stroke-width="2"/{gt}{lt}text x="{px}" y="59" fill="#0f172a" font-size="11" font-weight="bold" text-anchor="middle"{gt}🔍 จุดที่กำลังตรวจสอบ{lt}/text{gt}'
    return f'{lt}svg viewBox="0 0 680 295" style="width:100%;border-radius:14px;border:1px solid #cbd5e1;box-shadow:0 4px 12px rgba(0,0,0,0.08);"{gt}{defs}{env}{art}{pointer}{lt}/svg{gt}'
def draw_detail(si, i, cx, ok, lt, gt):
    s = f'{lt}ellipse cx="{cx}" cy="242" rx="52" ry="8" fill="#000000" opacity="0.15"/{gt}'
    if si == 0 and i == 0:
        s += f'{lt}polygon points="{cx-36},150 {cx+36},150 {cx+28},240 {cx-28},240" fill="#2563eb" stroke="#1e40af" stroke-width="2"/{gt}'
        s += f'{lt}line x1="{cx-15}" y1="155" x2="{cx-12}" y2="235" stroke="#3b82f6" stroke-width="2"/{gt}{lt}line x1="{cx+15}" y1="155" x2="{cx+12}" y2="235" stroke="#3b82f6" stroke-width="2"/{gt}'
        if ok:
            s += f'{lt}rect x="{cx-40}" y="140" width="80" height="10" rx="5" fill="#1d4ed8"/{gt}{lt}rect x="{cx-12}" y="134" width="24" height="6" rx="3" fill="#1e40af"/{gt}'
        else:
            s += f'{lt}ellipse cx="{cx}" cy="150" rx="34" ry="9" fill="#eab308"/{gt}{lt}circle cx="{cx-12}" cy="148" r="5" fill="#ef4444"/{gt}{lt}circle cx="{cx+14}" cy="149" r="6" fill="#22c55e"/{gt}'
            s += f'{lt}rect x="{cx-78}" y="138" width="76" height="9" rx="4" fill="#1d4ed8" transform="rotate(-28 {cx-40} 142)"/{gt}'
            s += f'{lt}g{gt}{lt}animateTransform attributeName="transform" type="translate" values="0,0;12,-10;-10,-12;6,-4;0,0" dur="2s" repeatCount="indefinite"/{gt}'
            s += f'{lt}ellipse cx="{cx-8}" cy="122" rx="6" ry="3.5" fill="#1e293b"/{gt}{lt}ellipse cx="{cx-10}" cy="117" rx="5" ry="2.5" fill="#e2e8f0" opacity="0.9"/{gt}{lt}circle cx="{cx-3}" cy="121" r="2" fill="#dc2626"/{gt}'
            s += f'{lt}ellipse cx="{cx+16}" cy="115" rx="6" ry="3.5" fill="#1e293b"/{gt}{lt}ellipse cx="{cx+14}" cy="110" rx="5" ry="2.5" fill="#e2e8f0" opacity="0.9"/{gt}{lt}circle cx="{cx+21}" cy="114" r="2" fill="#dc2626"/{gt}{lt}/g{gt}'
    elif si == 0 and i == 1:
        y1, y2 = (155, 105) if ok else (172, 122)
        s += f'{lt}rect x="{cx-44}" y="{y1}" width="88" height="68" fill="#d97706" stroke="#92400e" stroke-width="2"/{gt}{lt}line x1="{cx-44}" y1="{y1+16}" x2="{cx+44}" y2="{y1+16}" stroke="#b45309" stroke-width="2"/{gt}'
        s += f'{lt}rect x="{cx-32}" y="{y2}" width="64" height="50" fill="#f59e0b" stroke="#92400e" stroke-width="2"/{gt}'
        if ok:
            s += f'{lt}rect x="{cx-50}" y="223" width="100" height="17" fill="#64748b"/{gt}'
        else:
            s += f'{lt}polygon points="{cx-44},240 {cx-30},225 {cx-22},240" fill="#78350f"/{gt}'
            s += f'{lt}ellipse cx="{cx-52}" cy="242" rx="4" ry="1.8" fill="#0f172a"/{gt}{lt}ellipse cx="{cx-62}" cy="244" rx="4" ry="1.8" fill="#0f172a"/{gt}'
            s += f'{lt}g{gt}{lt}animateTransform attributeName="transform" type="translate" values="0,0;-16,0;0,0" dur="3.2s" repeatCount="indefinite"/{gt}'
            s += f'{lt}path d="M{cx+18} 236 Q{cx+45} 224 {cx+55} 238" stroke="#f472b6" stroke-width="3" fill="none"/{gt}'
            s += f'{lt}ellipse cx="{cx}" cy="235" rx="22" ry="11" fill="#475569"/{gt}{lt}circle cx="{cx-19}" cy="233" r="8" fill="#475569"/{gt}{lt}circle cx="{cx-13}" cy="224" r="5" fill="#94a3b8"/{gt}{lt}circle cx="{cx-27}" cy="234" r="2.5" fill="#f472b6"/{gt}{lt}circle cx="{cx-22}" cy="231" r="1.8" fill="#000"/{gt}{lt}/g{gt}'
    elif si == 0 and i == 2:
        s += f'{lt}rect x="{cx-62}" y="155" width="124" height="42" fill="#e2e8f0" stroke="#64748b" stroke-width="2"/{gt}{lt}rect x="{cx-56}" y="197" width="8" height="43" fill="#94a3b8"/{gt}{lt}rect x="{cx+48}" y="197" width="8" height="43" fill="#94a3b8"/{gt}'
        s += f'{lt}path d="M{cx} 155 L{cx} 118 Q{cx} 105 {cx+16} 105 L{cx+20} 113" stroke="#475569" stroke-width="5" fill="none"/{gt}'
        if not ok:
            s += f'{lt}rect x="{cx-56}" y="172" width="112" height="20" fill="#84cc16" opacity="0.45"/{gt}'
            s += f'{lt}g{gt}{lt}animateTransform attributeName="transform" type="translate" values="0,0;32,0;0,0" dur="2.5s" repeatCount="indefinite"/{gt}'
            s += f'{lt}ellipse cx="{cx-24}" cy="166" rx="11" ry="5.5" fill="#7c2d12"/{gt}{lt}circle cx="{cx-13}" cy="166" r="3.5" fill="#451a03"/{gt}'
            s += f'{lt}path d="M{cx-10} 164 Q{cx+4} 155 {cx+10} 157 M{cx-10} 168 Q{cx+4} 177 {cx+10} 175" stroke="#7c2d12" stroke-width="1.5" fill="none"/{gt}{lt}/g{gt}'
    elif si == 1:
        if i == 0:
            s += f'{lt}ellipse cx="{cx}" cy="215" rx="48" ry="26" fill="#1e293b" stroke="#0f172a" stroke-width="4"/{gt}{lt}ellipse cx="{cx}" cy="215" rx="24" ry="12" fill="{"#86efac" if ok else "#0284c7"}"/{gt}'
        elif i == 1:
            s += f'{lt}rect x="{cx-62}" y="200" width="124" height="40" rx="6" fill="#64748b"/{gt}{lt}rect x="{cx-56}" y="208" width="112" height="26" fill="{"#38bdf8" if ok else "#3f6212"}"/{gt}'
        else:
            s += f'{lt}rect x="{cx-48}" y="205" width="96" height="20" rx="4" fill="#92400e"/{gt}{lt}rect x="{cx-38}" y="185" width="80" height="20" rx="4" fill="#b45309"/{gt}'
        if not ok:
            s += f'{lt}g{gt}{lt}animateTransform attributeName="transform" type="translate" values="0,0;10,-12;-10,-8;0,0" dur="1.9s" repeatCount="indefinite"/{gt}'
            s += f'{lt}ellipse cx="{cx}" cy="168" rx="10" ry="3" fill="#0f172a"/{gt}{lt}ellipse cx="{cx-2}" cy="162" rx="7" ry="3" fill="#e2e8f0" opacity="0.85"/{gt}'
            s += f'{lt}line x1="{cx-6}" y1="171" x2="{cx-15}" y2="184" stroke="#0f172a" stroke-width="1.5" stroke-dasharray="2,2"/{gt}{lt}line x1="{cx+6}" y1="171" x2="{cx+15}" y2="184" stroke="#0f172a" stroke-width="1.5" stroke-dasharray="2,2"/{gt}{lt}/g{gt}'
    elif si == 2:
        if i == 0:
            s += f'{lt}rect x="{cx-58}" y="180" width="116" height="55" rx="6" fill="#ffffff" stroke="{"#16a34a" if ok else "#94a3b8"}" stroke-width="2"/{gt}{lt}rect x="{cx-50}" y="186" width="36" height="18" rx="4" fill="#e2e8f0"/{gt}'
            if not ok: s += f'{lt}circle cx="{cx+5}" cy="202" r="2.5" fill="#dc2626"/{gt}{lt}circle cx="{cx+18}" cy="212" r="2" fill="#dc2626"/{gt}'
        elif i == 1:
            s += f'{lt}ellipse cx="{cx}" cy="225" rx="60" ry="20" fill="{"#fed7aa" if ok else "#fb923c"}" stroke="#ea580c" stroke-width="2"/{gt}'
        else:
            s += f'{lt}rect x="{cx-42}" y="145" width="84" height="95" fill="#fde68a" stroke="#d97706" stroke-width="2"/{gt}{lt}line x1="{cx}" y1="145" x2="{cx}" y2="240" stroke="#d97706" stroke-width="2"/{gt}'
        if not ok:
            anim = "0,0;0,-20;0,0" if i == 1 else "0,0;20,0;0,0"
            s += f'{lt}g{gt}{lt}animateTransform attributeName="transform" type="translate" values="{anim}" dur="2s" repeatCount="indefinite"/{gt}{lt}ellipse cx="{cx-8}" cy="215" rx="7" ry="4.5" fill="#881337"/{gt}{lt}/g{gt}'
    else:
        if i == 0:
            s += f'{lt}rect x="{cx-55}" y="165" width="110" height="75" fill="none" stroke="{"#16a34a" if ok else "#92400e"}" stroke-width="5"/{gt}{lt}line x1="{cx-18}" y1="165" x2="{cx-18}" y2="240" stroke="#92400e" stroke-width="4"/{gt}{lt}line x1="{cx+18}" y1="165" x2="{cx+18}" y2="240" stroke="#92400e" stroke-width="4"/{gt}'
        elif i == 1:
            s += f'{lt}path d="M{cx-48} 240 Q{cx} {"222" if ok else "175"} {cx+48} 240 Z" fill="{"#84cc16" if ok else "#713f12"}"/{gt}'
        else:
            s += f'{lt}ellipse cx="{cx}" cy="218" rx="48" ry="26" fill="{"#a8a29e" if ok else "#57534e"}"/{gt}{lt}ellipse cx="{cx}" cy="222" rx="20" ry="13" fill="#1c1917"/{gt}'
        if not ok:
            s += f'{lt}g{gt}{lt}animateTransform attributeName="transform" type="translate" values="0,0;10,-10;-10,-8;0,0" dur="1.8s" repeatCount="indefinite"/{gt}{lt}ellipse cx="{cx}" cy="182" rx="7" ry="5" fill="#3f3f46"/{gt}{lt}/g{gt}'
    return s

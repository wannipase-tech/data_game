si, zi = S.si, S.zi
sc_name, bg, fl, zones = DATA[si]
zn, vec, clue, opts, san_ok, ctrl, ev, col = zones[zi]
step = S.pr[si][zi]

c1, c2 = st.columns([3, 1])
ns = c1.selectbox("เลือกสถานการณ์จำลอง", range(4), index=si, format_func=lambda i: DATA[i][0])
if ns != si:
    S.si, S.zi = ns, 0
    st.rerun()
c2.metric("คะแนนสะสม", f"{S.pt} คะแนน", f"สำเร็จ {sum(s >= 6 for r in S.pr for s in r)}/12 จุด")

lc, rc = st.columns([1.2, 1])
xs = [140, 340, 540]
lt, gt = chr(60), chr(62)
art = ""
for i in range(3):
    ok = S.pr[si][i] >= 4
    art += f'{lt}rect x="{xs[i]-48}" y="{180 if ok else 195}" width="96" height="{65 if ok else 50}" rx="10" fill="{zones[i][7]}" opacity="{0.35 if ok else 0.9}"/{gt}'
    art += f'{lt}text x="{xs[i]}" y="268" font-size="12" font-weight="bold" text-anchor="middle"{gt}{zones[i][0]}{lt}/text{gt}'
    if not ok:
        art += f'{lt}g{gt}{lt}animateTransform attributeName="transform" type="translate" values="0,0;12,-10;-10,-6;0,0" dur="2s" repeatCount="indefinite"/{gt}{lt}ellipse cx="{xs[i]}" cy="175" rx="12" ry="6" fill="#1e293b"/{gt}{lt}circle cx="{xs[i]+10}" cy="175" r="4" fill="#dc2626"/{gt}{lt}/g{gt}'

dot_c = "#10b981" if step >= 4 else "#ef4444"
svg = f'{lt}svg viewBox="0 0 680 285" style="width:100%;border-radius:12px;background:{bg}"{gt}{lt}rect width="680" height="235" fill="{bg}"/{gt}{lt}rect y="235" width="680" height="50" fill="{fl}"/{gt}{art}{lt}circle cx="{xs[zi]}" cy="90" r="11" fill="{dot_c}"/{gt}{lt}/svg{gt}'
lc.markdown(svg, unsafe_allow_html=True)

sz = lc.radio("เลือกจุดสำรวจ", [0, 1, 2], index=zi, horizontal=True, format_func=lambda i: f"{'✅' if S.pr[si][i]>=6 else '❗'} {zones[i][0]} ({min(S.pr[si][i],5)}/5)")
if sz != zi:
    S.zi = sz
    st.rerun()

rc.subheader(f"📍 {zn} — ขั้นที่ {min(step, 5)}/5")
if step == 1:
    rc.info(f"🔍 **ขั้นที่ 1 สำรวจ:** {clue}")
    if rc.button("บันทึกผลสำรวจ → ไปขั้นที่ 2 ➡️", type="primary"):
        S.pt += 10; S.pr[si][zi] = 2; st.rerun()
elif step == 2:
    ans = rc.radio("🦠 **ขั้นที่ 2 จำแนกชนิด:** พาหะนำโรคเป้าหมายคือชนิดใด?", opts)
    if rc.button("ยืนยันการจำแนกชนิด ➡️", type="primary"):
        if ans == vec:
            S.pt += 10; S.pr[si][zi] = 3; st.rerun()
        else:
            rc.error("❌ ยังไม่ถูกต้อง ลองสังเกตหลักฐานอีกครั้ง")
elif step == 3:
    rc.success(f"💡 **คำแนะนำสุขาภิบาล:** {san_ok}")
    ans = rc.radio("🧹 **ขั้นที่ 3 ปรับปรุงสุขาภิบาล:** เลือกวิธีปฏิบัติที่ถูกต้อง", [san_ok, "ฉีดพ่นสารเคมีทันทีโดยไม่ปรับปรุงสภาพแวดล้อม"])
    if rc.button("ดำเนินการปรับปรุงสุขาภิบาล ➡️", type="primary"):
        if ans == san_ok:
            S.pt += 15; S.pr[si][zi] = 4; st.rerun()
        else:
            rc.warning("⚠️ ผิดหลัก! ต้องปรับปรุงสุขาภิบาลเพื่อตัดแหล่งเพาะพันธุ์ก่อน")
elif step == 4:
    rc.info(f"⚙️ **ขั้นที่ 4 จัดการ ≥ 2 วิธี (ไม่ใช้เคมี + ใช้เคมี):** {ctrl}")
    if rc.button("ดำเนินการควบคุมทั้ง 2 วิธีร่วมกัน ➡️", type="primary"):
        S.pt += 15; S.pr[si][zi] = 5; st.rerun()
elif step == 5:
    rc.info(f"📊 **ขั้นที่ 5 ติดตามประเมินผล:** {ev}")
    if rc.button("ยืนยันการประเมินผล และเสร็จสิ้นจุดนี้ ✅", type="primary"):
        S.pt += 10; S.pr[si][zi] = 6; st.rerun()
else:
    rc.success(f"🎉 **{zn}** จัดการครบทั้ง 5 ขั้นตอนเรียบร้อยแล้ว!")
    if rc.button("🔄 รีเซ็ตคะแนนทั้งหมด"):
        S.clear(); st.rerun()

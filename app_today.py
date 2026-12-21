import streamlit as st

st.set_page_config(page_title="BTS 東京公演 当選シミュレーター", page_icon="💜", layout="centered")

st.markdown("""
<style>
:root { --primary-color: #8b5cc7; }
.stApp {background:linear-gradient(135deg,#fbf7ff 0%,#f2eaff 48%,#fff8fc 100%); color:#44345d;}
.block-container {max-width:900px;padding-top:1.2rem;padding-bottom:2rem;}
h1,h2,h3 {color:#58377f!important;}
p,label,.stMarkdown,.stCaption {color:#514663;}
.hero {
 position:relative; isolation:isolate; overflow:hidden;
 background:radial-gradient(ellipse at 16% 0%,rgba(255,255,255,.96) 0%,rgba(255,255,255,0) 36%),
            radial-gradient(ellipse at 88% 100%,rgba(255,220,241,.78) 0%,rgba(255,220,241,0) 38%),
            linear-gradient(125deg,#eee4ff 0%,#d9c5f5 28%,#f8efff 58%,#ead9fb 78%,#fff0f7 100%);
 border:1px solid #d9c4f0; color:#563b78; border-radius:26px; padding:24px 16px 22px;
 text-align:center; margin-bottom:18px; box-shadow:0 12px 32px rgba(100,65,145,.16),inset 0 1px 0 rgba(255,255,255,.95);
}
.hero:before {content:"";position:absolute;inset:9px;border:1px solid rgba(255,255,255,.72);border-radius:19px;pointer-events:none;z-index:-1;}
.hero:after {content:"✧ ･ﾟ: * ✦ ･ﾟ:*  ✦  *:･ﾟ ✧";position:absolute;left:0;right:0;bottom:8px;text-align:center;color:rgba(126,83,174,.42);font-size:10px;letter-spacing:.42em;pointer-events:none;z-index:-1;}
.hero .title {text-shadow:0 1px 0 #fff,0 3px 14px rgba(116,76,164,.16);letter-spacing:.09em;}
.hero .sub {letter-spacing:.035em;}
.hero .spark {text-shadow:0 0 9px rgba(255,255,255,.98),0 0 16px rgba(177,139,220,.7),0 0 25px rgba(255,255,255,.55);}
.hero svg {filter:drop-shadow(0 5px 9px rgba(102,66,145,.20));}
.hero .ornament {color:#fff7d9;text-shadow:0 0 5px #fff,0 0 13px #c49be9;letter-spacing:.55em;font-size:.82rem;margin:5px 0;}
.hero .title {font-size:1.45rem;font-weight:800;letter-spacing:.04em;color:#563b78;}
.hero .sub {font-size:.9rem;color:#705d83;}
.spark {color:#9b70cf;letter-spacing:.5em;}
.result {background:linear-gradient(120deg,#f7f1ff,#fff);border:1px solid #e3d2f5;border-radius:16px;padding:13px 15px;margin:8px 0;box-shadow:0 4px 14px rgba(112,76,145,.07);}
.result strong {color:#56347f;}
.note {font-size:.82rem;color:#766b82;}
/* Streamlit標準の赤い選択色をラベンダーに統一 */
input[type="checkbox"], input[type="radio"] {accent-color:#8b5cc7 !important;}
div[data-testid="stCheckbox"] input:checked, div[data-testid="stRadio"] input:checked {accent-color:#8b5cc7 !important;}
div[data-baseweb="radio"] > div:first-child {border-color:#a982d5 !important;}
div[data-baseweb="radio"] input:checked + div {background:#8b5cc7 !important;border-color:#8b5cc7 !important;}
div[data-baseweb="tag"] {background:#e9dcfa !important;color:#58377f !important;border:1px solid #d5c0ef !important;}
div[data-baseweb="select"] > div, div[data-baseweb="input"] > div {border-color:#d9c7ef !important;border-radius:12px !important;}
div[data-testid="stSlider"] [data-baseweb="slider"] div[role="slider"] {background:#8b5cc7 !important;border-color:#8b5cc7 !important;}
div[data-testid="stSlider"] [data-baseweb="slider"] div[data-testid="stTickBar"] {background:#cdb5eb !important;}
div.stButton>button {background:linear-gradient(90deg,#9b70cf,#c29be8);color:white;border:0;border-radius:16px;min-height:3rem;font-weight:700;box-shadow:0 4px 12px #8b5cc733;}
div.stButton>button:hover {background:linear-gradient(90deg,#8153b8,#ad82db);color:white;border:0;}
div[data-testid="stProgressBar"]>div>div {background:linear-gradient(90deg,#8b5cc7,#c6a5e8);}
div[data-testid="stExpander"] {border:1px solid #e5d8f2;border-radius:14px;background:#ffffffcc;}
hr {border-color:#e8dcf4;}
</style>
""", unsafe_allow_html=True)

# Simple original light-stick illustration
stick = """
<svg width="124" height="142" viewBox="0 0 160 184" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="紫色にきらめく丸いライトスティック">
<defs>
 <radialGradient id="glass" cx="34%" cy="24%" r="78%">
  <stop offset="0" stop-color="#ffffff" stop-opacity=".98"/>
  <stop offset=".38" stop-color="#f8efff" stop-opacity=".94"/>
  <stop offset=".72" stop-color="#d9bafa" stop-opacity=".88"/>
  <stop offset="1" stop-color="#9b70c9" stop-opacity=".96"/>
 </radialGradient>
 <linearGradient id="glassEdge" x1="0" y1="0" x2="1" y2="1">
  <stop stop-color="#ffffff"/><stop offset=".55" stop-color="#ead8ff"/><stop offset="1" stop-color="#a77bd4"/>
 </linearGradient>
 <linearGradient id="handle" x1="0" y1="0" x2="1" y2="0">
  <stop stop-color="#b89bd8"/><stop offset=".28" stop-color="#ffffff"/><stop offset=".55" stop-color="#e9d9fa"/><stop offset=".82" stop-color="#ffffff"/><stop offset="1" stop-color="#a98acb"/>
 </linearGradient>
 <filter id="glow"><feGaussianBlur stdDeviation="3.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
 <clipPath id="orbClip"><circle cx="80" cy="67" r="48"/></clipPath>
</defs>
<!-- round transparent globe: deliberately circular, never fan-shaped -->
<circle cx="80" cy="67" r="51" fill="#c9a8ed" opacity=".22" filter="url(#glow)"/>
<circle cx="80" cy="67" r="48" fill="url(#glass)" stroke="url(#glassEdge)" stroke-width="3.2"/>
<g clip-path="url(#orbClip)">
 <ellipse cx="57" cy="35" rx="18" ry="9" transform="rotate(-35 57 35)" fill="#ffffff" opacity=".78"/>
 <path d="M36 77 Q80 104 124 77" fill="none" stroke="#ffffff" stroke-width="2" opacity=".55"/>
 <path d="M80 42 L67 72 L80 65 L93 72 Z" fill="#8d62bb" opacity=".88"/>
 <path d="M67 72 L80 88 L93 72" fill="none" stroke="#ffffff" stroke-width="2.2" opacity=".9"/>
 <circle cx="55" cy="84" r="3" fill="#fff7d8"/><circle cx="105" cy="51" r="2.4" fill="#fff"/>
</g>
<circle cx="80" cy="67" r="48" fill="none" stroke="#ffffff" stroke-width="1.2" opacity=".75"/>
<!-- slim grip and collar -->
<path d="M68 113 Q80 118 92 113 L90 124 Q80 129 70 124 Z" fill="#e7d8f7" stroke="#ffffff" stroke-width="1.5"/>
<path d="M72 122 L88 122 L91 165 Q91 171 85 172 L75 172 Q69 171 69 165 Z" fill="url(#handle)" stroke="#c9b1e3" stroke-width="2"/>
<path d="M72 137 H88 M72 144 H88 M73 151 H87" stroke="#aa8acb" stroke-width="1.5" opacity=".75"/>
<path d="M80 174 Q80 178 76 178 H84 Q80 178 80 174Z" fill="#b99bd8"/>
<!-- fine twinkles around the globe -->
<g fill="#fff7d9" stroke="#fff" stroke-width=".7" filter="url(#glow)">
 <path d="M19 40 L22 31 L25 40 L34 43 L25 46 L22 55 L19 46 L10 43Z"/>
 <path d="M128 27 L130 20 L132 27 L139 29 L132 31 L130 38 L128 31 L121 29Z"/>
 <path d="M126 94 L128 88 L130 94 L136 96 L130 98 L128 104 L126 98 L120 96Z"/>
</g>
<circle cx="37" cy="104" r="2.2" fill="#fff"/><circle cx="117" cy="115" r="2.5" fill="#fff4ce"/><circle cx="43" cy="18" r="1.8" fill="#fff"/>
</svg>
"""
st.markdown(f"""
<div class="hero">
<div class="ornament">✧　⋆｡˚　✦　˚｡⋆　✧</div>
<div class="spark">✦ ✧ ✦ ✧ ✦</div>
<div class="title">BTS LOTTERY SIMULATOR</div>
{stick}
<div style="font-size:1.18rem;font-weight:800;">東京公演 当選シミュレーター</div>
<div class="sub">7公演の当選見込みをチェック 💜</div>
<div class="ornament">✦　･ﾟ: *　✧　* :ﾟ･　✦</div>
</div>
""", unsafe_allow_html=True)

st.subheader("① 申し込む先行受付")
presale_order = ["CD購入者先行", "日本公式FC先行", "日本公式MOBILE先行", "GLOBAL FC先行"]
chosen_presales = st.multiselect("申し込む先行を選んでね", presale_order, default=presale_order)
chosen_presales = [p for p in presale_order if p in chosen_presales]

st.subheader("② 申し込む席種")
a, b = st.columns(2)
with a:
    use_vvip = st.checkbox("VVIP・VIP枠", value=True)
    vvip_seat = st.radio("席種", ["VVIP", "VIP"], horizontal=True, disabled=not use_vvip, key="vvip")
with b:
    use_ss = st.checkbox("SS・S・A枠", value=True)
    ss_seat = st.radio("席種", ["SS", "S", "A"], horizontal=True, disabled=not use_ss, key="ss")

st.subheader("③ 公演日と枚数")
shows = ["4/8(木)", "4/10(土)", "4/11(日)", "4/24(土)", "4/25(日)", "4/27(火)", "4/28(水)"]
selected_shows = st.multiselect("申し込む公演日", shows, default=shows)
ticket_counts = {}
weekends = {"4/10(土)", "4/11(日)", "4/24(土)", "4/25(日)"}
if selected_shows:
    cols = st.columns(2)
    for i, show in enumerate(selected_shows):
        default_n = 2 if show in weekends else 1
        with cols[i % 2]:
            ticket_counts[show] = st.selectbox(f"{show}の枚数", [1, 2, 3, 4], index=default_n-1, key=f"n_{show}")

st.subheader("④ 当選しやすさの想定")
scenario = st.radio("想定を選んでね", ["高め（当たりにくい）", "標準", "低め（当たりやすい）"], index=1, horizontal=True)

if st.button("💜 当選見込みを計算する", use_container_width=True):
    if not chosen_presales:
        st.error("先行受付を1つ以上選んでね。")
    elif not selected_shows:
        st.error("公演日を1つ以上選んでね。")
    elif not (use_vvip or use_ss):
        st.error("席種を1つ以上選んでね。")
    else:
        # All values below are illustrative assumptions, not official odds or disclosed allocations.
        base = {"高め（当たりにくい）": 0.010, "標準": 0.020, "低め（当たりやすい）": 0.035}[scenario]
        presale_factor = {
            "CD購入者先行": 1.00,
            "日本公式FC先行": 0.82,
            "日本公式MOBILE先行": 0.68,
            "GLOBAL FC先行": 0.54,
        }
        seat_factors = []
        if use_vvip:
            seat_factors.append({"VVIP": 0.42, "VIP": 0.70}[vvip_seat])
        if use_ss:
            seat_factors.append({"SS": 0.90, "S": 1.08, "A": 1.20}[ss_seat])
        seat_factor = min(1.55, sum(seat_factors))

        # Track each date separately. A date already won in an earlier presale
        # is treated as unavailable in later presales.
        no_win_by_show = {show: 1.0 for show in selected_shows}
        cumulative = 0.0
        rows = []
        for presale in chosen_presales:
            for show in selected_shows:
                n = ticket_counts[show]
                ticket_factor = {1: 1.00, 2: 0.88, 3: 0.77, 4: 0.68}[n]
                p = min(0.15, max(0.001, base * presale_factor[presale] * seat_factor * ticket_factor))
                no_win_by_show[show] *= (1 - p)
            new_cumulative = 1 - __import__("math").prod(no_win_by_show.values())
            newly_won = max(0.0, new_cumulative - cumulative)
            rows.append((presale, newly_won, new_cumulative))
            cumulative = new_cumulative

        st.subheader("シミュレーション結果")
        for name, new_chance, total in rows:
            st.markdown(f"""
            <div class="result">
              <strong>{name}</strong><br>
              この先行で初めて1公演以上当たる見込み<br>
              <span style="font-size:1.25rem;font-weight:800;color:#3e2857;">{new_chance*100:.1f}%</span><br>
              ここまでの累計：<b>{total*100:.1f}%</b>
            </div>
            """, unsafe_allow_html=True)
            st.progress(min(total, 1.0))
        st.markdown(f"### 💜 1公演以上当たる累計見込み：{cumulative*100:.1f}%")
        st.caption("※仮定に基づく試算です。実際の応募人数・席種別応募数・受付枠・抽選方式は非公開のため、実際の当選確率ではありません。")

with st.expander("このシミュレーターについて"):
    st.write("先行受付ごとに異なる仮定を置いて比較します。前の先行で当選した公演は、後の先行では対象外として扱う想定です。")
    st.write("先行ごとの係数や枚数補正は仮置きで、公式データではありません。実際の受付条件・枚数制限は必ず公式案内を確認してください。")
    st.write("これは操作確認用の試作版です。友達に公開する前に、実際の抽選ルールに合わせて計算モデルの検証が必要です。")

st.markdown("<p class='note' style='text-align:center;padding:14px 0;'>✦ ARMYの願いが届きますように ✦</p>", unsafe_allow_html=True)

BTS 東京7公演 当選シミュレーター（アミボム紫版）

起動方法：
1. ZIPを解凍する
2. ターミナルでこのフォルダに移動する
3. python3 -m streamlit run app.py

注意：
表示される確率は仮定に基づく試算で、実際の当選確率ではありません。
応募人数・席種別応募数・受付枠・抽選方式は非公開です。
友達に公開する前に、公式の受付条件と枚数制限を確認し、計算モデルを検証してください。

streamlit>=1.30

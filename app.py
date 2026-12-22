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

st.caption("最初はすべて未選択です。申し込む内容を選んでから計算してください。")
st.subheader("① 申し込む先行受付")
presale_order = ["CD購入者先行", "日本公式FC先行", "日本公式MOBILE先行", "GLOBAL FC先行"]
chosen_presales = st.multiselect("申し込む先行を選んでね", presale_order, default=[])
chosen_presales = [p for p in presale_order if p in chosen_presales]

st.subheader("② 申し込む席種")
a, b = st.columns(2)
with a:
    use_vvip = st.checkbox("VVIP・VIP枠", value=False)
    vvip_choice = st.selectbox("席種", ["選択してください", "VVIP", "VIP"], index=0, disabled=not use_vvip, key="vvip")
with b:
    use_ss = st.checkbox("SS・S・A枠", value=False)
    ss_choice = st.selectbox("席種", ["選択してください", "SS", "S", "A"], index=0, disabled=not use_ss, key="ss")

st.caption("現在のモデルでは、選んだ席種の組み合わせを選択した全公演に共通して適用します。")
st.subheader("③ 公演日と枚数")
shows = ["4/8(木)", "4/10(土)", "4/11(日)", "4/24(土)", "4/25(日)", "4/27(火)", "4/28(水)"]
selected_shows = st.multiselect("申し込む公演日", shows, default=[])
ticket_counts = {}

if selected_shows:
    cols = st.columns(2)
    for i, show in enumerate(selected_shows):
        with cols[i % 2]:
            ticket_counts[show] = st.selectbox(
                f"{show}の枚数", ["選択してください", 1, 2, 3, 4],
                index=0, key=f"n_{show}"
            )

st.subheader("④ 当選しやすさの想定")
scenario = st.radio("想定を選んでね", ["選択してください", "きびしめ", "標準", "やさしめ"], index=0, horizontal=True)


if st.button("💜 当選見込みを計算する", use_container_width=True):
    if not chosen_presales:
        st.error("先行受付を1つ以上選んでね。")
    elif not selected_shows:
        st.error("公演日を1つ以上選んでね。")
    elif not (use_vvip or use_ss):
        st.error("席種グループを1つ以上選んでね。")
    elif use_vvip and vvip_choice == "選択してください":
        st.error("VVIP・VIP枠の席種を選んでね。")
    elif use_ss and ss_choice == "選択してください":
        st.error("SS・S・A枠の席種を選んでね。")
    elif any(ticket_counts.get(show) == "選択してください" for show in selected_shows):
        st.error("選んだ公演日の枚数をすべて選んでね。")
    elif scenario == "選択してください":
        st.error("きびしめ・標準・やさしめから想定を選んでね。")
    else:
        from lottery_model import calculate_exact

        seats_by_show = {}
        for show in selected_shows:
            selected_seats = []
            if use_vvip:
                selected_seats.append(vvip_choice)
            if use_ss:
                selected_seats.append(ss_choice)
            seats_by_show[show] = selected_seats

        result = calculate_exact(
            selected_shows=selected_shows,
            chosen_presales=[p for p in presale_order if p in chosen_presales],
            scenario=scenario,
            seats_by_show=seats_by_show,
            tickets_by_show=ticket_counts,
        )

        st.subheader("シミュレーション結果")
        for row in result["rows"]:
            st.markdown(f"""
            <div class="result">
              <strong>{row['presale']}</strong><br>
              この先行で初めて1公演以上当選する見込み<br>
              <span style="font-size:1.25rem;font-weight:800;color:#3e2857;">{row['first_hit']*100:.1f}%</span><br>
              ここまでの累計：<b>{row['cumulative']*100:.1f}%</b>
            </div>
            """, unsafe_allow_html=True)
            st.progress(row["cumulative"])
        st.markdown(f"### 💜 1公演以上当たる累計見込み：{result['total']*100:.1f}%")
        st.caption("※3つの想定と各係数は独自の仮定です。公式の当選確率ではなく、実際の応募人数・席種別応募数・受付枠・抽選方式を反映したものではありません。")

with st.expander("このシミュレーターについて"):
    st.write("各公演は、いったん当選した後の先行受付では再度抽選対象にしない前提で、先行順に計算します。")
    st.write("きびしめ・標準・やさしめは、実際の倍率が非公開であることを踏まえた独自の想定です。数字は公式データに基づくものではありません。")
    st.write("席種の組み合わせ・先行ごとの応募資格・枚数制限は受付によって異なります。実際の応募前に必ず公式案内をご確認ください。")
    st.write("この結果は応募方針を比較するための参考シミュレーションであり、公式の当選確率や当選を保証するものではありません。")

st.markdown("<p class='note' style='text-align:center;padding:14px 0;'>✦ ARMYの願いが届きますように ✦</p>", unsafe_allow_html=True)

import streamlit as st
import random
import pandas as pd

st.set_page_config(page_title="BTS 抽選シミュレーター", page_icon="💜", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700;800&display=swap');
html, body, [class*="css"] {font-family:'Noto Sans JP',sans-serif;}
.stApp {background:radial-gradient(circle at 12% 8%,#fff 0,#fbf7ff 35%,#f4edff 72%,#fff3f8 100%);color:#40334f;}
.block-container{max-width:1120px;padding-top:1.5rem;padding-bottom:3rem;}
.hero{border:1px solid #eadcf9;border-radius:26px;padding:26px 30px;margin-bottom:20px;
background:linear-gradient(115deg,rgba(232,218,255,.96),rgba(255,225,239,.96));
box-shadow:0 9px 26px rgba(105,70,140,.12);position:relative;overflow:hidden;}
.hero h1{color:#57377c!important;margin:0;font-size:2rem;}
.hero p{color:#725b88;margin:.55rem 0 0;}
.spark{font-size:1.15rem;letter-spacing:.25rem;color:#a77bd5;}
h2,h3{color:#624184!important;}
div[data-testid="stVerticalBlockBorderWrapper"]{background:rgba(255,255,255,.9);border:1px solid #eadff4;border-radius:18px;box-shadow:0 5px 18px rgba(105,70,140,.06);}
.stButton>button{background:linear-gradient(90deg,#a77be0,#e99abb);color:white;border:0;border-radius:15px;font-weight:800;padding:.7rem 1.2rem;}
.stButton>button:hover{color:white;border:0;filter:brightness(1.05);}
div[data-baseweb="select"]>div,div[data-baseweb="input"]>div{background:#fff!important;border-color:#e5d8ef!important;border-radius:11px!important;}
div[data-testid="stMetric"]{background:#fff;border:1px solid #eadff4;border-radius:16px;padding:14px 16px;}
div[data-testid="stMetricLabel"]{color:#806b94!important;}
div[data-testid="stMetricValue"]{color:#65438a!important;}
.stCaption{color:#7b6b89;}
hr{border-color:#eadff4;}
</style>
""", unsafe_allow_html=True)

EVENTS = ["4/10（土）", "4/11（日）", "4/24（土）", "4/25（日）"]

st.markdown("""
<div class="hero">
 <div class="spark">✧･ﾟ: *✧･ﾟ:* 💜 *:･ﾟ✧*:･ﾟ✧</div>
 <h1>💜 BTS チケット抽選シミュレーター</h1>
 <p>あなたの申し込み方で、当選の可能性をシミュレーション ✨</p>
 <div class="spark">♡　✦　♡　✦　♡</div>
</div>
""", unsafe_allow_html=True)

st.info("※仮の当選確率によるシミュレーションです。実際の倍率・当選確率・公式抽選ルールを予測するものではありません。")

with st.container(border=True):
    st.subheader("🌷 基本設定")
    c1,c2,c3 = st.columns(3)
    with c1:
        seat = st.selectbox("希望席種", ["VVIP","SS"])
    with c2:
        price = st.number_input("チケット1枚の金額（円）", min_value=0, step=1000, value=65000)
    with c3:
        trials = st.selectbox("シミュレーション回数", [1000,5000,10000,30000,50000], index=2)

st.subheader("🎟️ 1次〜4次の申し込み設定")
st.caption("各公演について、代表者1人で申し込む枚数（1枚または2枚）を設定できます。2枚申し込みは「代表者1人が2枚申し込む」想定です。")

defaults = [
    (["4/10（土）","4/11（日）","4/24（土）","4/25（日）"], 20),
    (["4/10（土）","4/11（日）","4/24（土）","4/25（日）"], 15),
    (["4/10（土）","4/11（日）","4/24（土）","4/25（日）"], 10),
    (["4/10（土）","4/11（日）","4/24（土）","4/25（日）"], 5),
]
round_settings=[]
for r in range(4):
    with st.expander(f"💗 {r+1}次抽選", expanded=(r==0)):
        chosen=st.multiselect(f"{r+1}次で申し込む公演", EVENTS, default=defaults[r][0], key=f"events_{r}")
        probability=st.slider(f"{r+1}次の仮の当選確率（公演ごと）",0,100,defaults[r][1],format="%d%%",key=f"prob_{r}")
        st.markdown("**公演ごとの申し込み枚数**")
        quantities={}
        cols=st.columns(2)
        for idx,event in enumerate(EVENTS):
            with cols[idx%2]:
                quantities[event]=st.selectbox(event,[1,2],index=1,key=f"qty_{r}_{idx}",format_func=lambda x:f"{x}枚")
        round_settings.append((chosen,probability/100,quantities))

if st.button("✨ 抽選シミュレーション開始 ♡",use_container_width=True):
    total_wins=0
    all_lost=0
    wins_per_trial=[]
    costs=[]
    round_win_counts=[0,0,0,0]
    round_ticket_counts=[0,0,0,0]
    for _ in range(trials):
        won=set()
        n_wins=0
        cost=0
        for r,(chosen,p,qtys) in enumerate(round_settings):
            eligible=[e for e in chosen if e not in won]
            for event in eligible:
                if random.random()<p:
                    won.add(event)
                    n_wins+=1
                    round_win_counts[r]+=1
                    n=qtys[event]
                    round_ticket_counts[r]+=n
                    cost+=n*price
        wins_per_trial.append(n_wins)
        costs.append(cost)
        if n_wins==0:
            all_lost+=1

    at_least_one=sum(x>0 for x in wins_per_trial)/trials*100
    no_win=all_lost/trials*100
    avg_wins=sum(wins_per_trial)/trials
    avg_cost=sum(costs)/trials
    avg_tickets=sum(costs)/(price*trials) if price else 0

    st.markdown("---")
    st.subheader("🌟 シミュレーション結果")
    a,b,c=st.columns(3)
    a.metric("1公演以上当選する確率",f"{at_least_one:.1f}%")
    b.metric("全公演落選する確率",f"{no_win:.1f}%")
    c.metric("平均当選公演数",f"{avg_wins:.2f}公演")
    d,e=st.columns(2)
    d.metric("平均チケット代（1試行あたり）",f"約 {avg_cost:,.0f}円")
    e.metric("平均当選チケット枚数",f"{avg_tickets:.2f}枚")

    st.markdown("#### 💜 各次の当選公演数")
    st.bar_chart(pd.DataFrame({"当選公演数":round_win_counts},index=["1次","2次","3次","4次"]),color="#b993e6")
    st.markdown("#### ✨ 当選公演数の分布")
    dist=pd.Series(wins_per_trial).value_counts().sort_index()
    st.bar_chart(pd.DataFrame({"割合（%）":dist.values/trials*100},index=[f"{i}公演" for i in dist.index]),color="#e9a5c5")
    st.caption(f"席種：{seat} ／ 試行回数：{trials:,}回")
    st.caption("当選した公演ごとに、その抽選回で設定した枚数×チケット単価で費用を計算しています。")

else:
    st.markdown("""
    <div class="hero">
      <h3>🫧 使い方</h3>
      <p>1次〜4次それぞれの申し込み公演・仮の当選確率・公演ごとの枚数を設定してね。</p>
      <p>前の抽選で当選した公演は、次の抽選では自動的に対象外になります。</p>
      <p>キラキラのボタンを押すと結果が表示されるよ ♡</p>
    </div>
    """,unsafe_allow_html=True)

import streamlit as st
import matplotlib.pyplot as plt

st.title("Mahkûmlar İkilemi Simülasyonu")
st.write("TÜBİTAK 2204 Projesi için etkileşimli Python uygulaması")

def payoff(coop1, coop2):
    if coop1 and coop2: return 3, 3
    if coop1 and not coop2: return 0, 5
    if not coop1 and coop2: return 5, 0
    return 1, 1

def simulate(strategy1, strategy2, rounds=20):
    scores = [0, 0]
    history1, history2 = [], []
    for _ in range(rounds):
        coop1 = strategy1(history1[-1] if history1 else True)
        coop2 = strategy2(history2[-1] if history2 else True)
        s1, s2 = payoff(coop1, coop2)
        scores[0] += s1
        scores[1] += s2
        history1.append(coop1)
        history2.append(coop2)
    return scores, history1, history2

# Stratejiler
def always_coop(_): 
    return True

def always_defect(_): 
    return False

def tit_for_tat(prev): 
    return prev if prev is not None else True

strategy_options = {
    "Her Zaman İş Birliği": always_coop,
    "Her Zaman İhanet": always_defect,
    "Tit for Tat": tit_for_tat
}

st.sidebar.header("Strateji Seçimi")
p1 = st.sidebar.selectbox("Oyuncu 1 Stratejisi", strategy_options.keys())
p2 = st.sidebar.selectbox("Oyuncu 2 Stratejisi", strategy_options.keys())
rounds = st.sidebar.slider("Tur Sayısı", 5, 50, 20)

if st.button("Simülasyonu Başlat"):
    scores, h1, h2 = simulate(strategy_options[p1], strategy_options[p2], rounds)

    fig, ax = plt.subplots()
    ax.plot(h1, label="Oyuncu 1 (İş Birliği=1)")
    ax.plot(h2, label="Oyuncu 2 (İş Birliği=1)")
    ax.set_xlabel("Tur")
    ax.set_ylabel("Davranış")
    ax.legend()
    st.pyplot(fig)

    st.success(f"Toplam Puanlar → Oyuncu 1: {scores[0]} | Oyuncu 2: {scores[1]}")
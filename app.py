import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Presentasi Magnolia", page_icon="📊", layout="wide")
st.markdown("""
<style>
.block-container{padding-top:1.7rem}
.hero{padding:2rem;border-radius:18px;background:linear-gradient(115deg,#10243a,#174a63,#267b78);color:white}
.hero h1{color:white;font-size:2.5rem}.hero p{font-size:1.05rem}
.takeaway{padding:1rem;border-left:5px solid #269b87;background:rgba(38,155,135,.09);border-radius:8px}
</style>
""", unsafe_allow_html=True)

PCR = {"R²":0.2729,"MAE":2.3846,"MSE":9.0113,"RMSE":3.0019}
PCR_CV = {"R²":0.1361,"MAE":2.5363,"RMSE":3.1786}
PLS = {"R²":0.2859,"MAE":2.4563,"RMSE":3.0350}

def metrics(d, names):
    cols=st.columns(len(names))
    for c,n in zip(cols,names): c.metric(n,f"{d[n]:.4f}")

st.markdown('<div class="hero"><h1>Analisis Data Magnolia</h1><p>Regresi • Principal Component Regression (PCR) • Partial Least Squares (PLS)</p></div>',unsafe_allow_html=True)
page=st.sidebar.radio("Navigasi",["Gambaran Penelitian","1. Regresi","2. PCR","3. Partial Least Squares","Perbandingan & Kesimpulan"])

if page=="Gambaran Penelitian":
    st.header("Gambaran umum penelitian")
    st.write("Penelitian mengkaji hubungan faktor diskon dan promosi dengan kecenderungan pembelian impulsif (impulse buying). Dua pendekatan regresi berbasis komponen yang dibahas adalah PCR dan PLS.")
    a,b,c=st.columns(3)
    a.info("**01 · Regresi**\\n\\nKonsep hubungan variabel X dan Y serta dasar pemodelan.")
    b.info("**02 · PCR**\\n\\nPCA membentuk komponen dari X, lalu komponen diregresikan terhadap Y.")
    c.info("**03 · PLS**\\n\\nKomponen laten dibentuk dengan mempertimbangkan hubungan X dan Y.")
    st.subheader("Variabel penelitian")
    st.markdown("- **Prediktor (X):** Q1–Q10, butir terkait diskon dan promosi.\\n- **Respons (Y):** Q15, frekuensi pembelian tidak terencana dalam satu bulan terakhir.\\n- **Data analisis:** 150 observasi bersih, berdasarkan dokumen analisis PCR.")
    st.success("Alur: data → persiapan → pemodelan → evaluasi → perbandingan PCR dan PLS.")

elif page=="1. Regresi":
    st.header("Bagian 1 — Regresi")
    st.subheader("Apa itu regresi?")
    st.write("Regresi adalah metode statistik untuk memodelkan hubungan antara variabel respons (Y) dengan satu atau lebih variabel prediktor (X). Model dapat digunakan untuk menjelaskan hubungan dan menghasilkan prediksi.")
    st.latex(r"Y = \\beta_0 + \\beta_1X_1 + \\beta_2X_2 + \\cdots + \\beta_pX_p + \\varepsilon")
    st.subheader("Penerapan dalam penelitian Magnolia")
    st.markdown("- **Y = Q15:** frekuensi pembelian impulsif.\\n- **X = Q1–Q10:** faktor yang berkaitan dengan diskon dan promosi.\\n- Regresi menjadi dasar pemodelan setelah variabel prediktor disiapkan.")
    st.subheader("Mengapa menggunakan pendekatan berbasis komponen?")
    st.write("Jika beberapa prediktor saling berkorelasi, multikolinearitas dapat membuat koefisien regresi kurang stabil. PCR dan PLS merangkum informasi prediktor menjadi sejumlah komponen untuk membangun model.")
    st.markdown('<div class="takeaway"><b>Batas bagian Regresi:</b> konsep regresi, peran X dan Y, persamaan umum, dan alasan penggunaan metode berbasis komponen. Pembentukan komponen PCA dijelaskan pada bagian PCR.</div>',unsafe_allow_html=True)

elif page=="2. PCR":
    st.header("Bagian 2 — Principal Component Regression (PCR)")
    st.write("PCR menggabungkan Principal Component Analysis (PCA) dan regresi. PCA membentuk komponen utama dari variabel X, kemudian komponen terpilih digunakan sebagai prediktor dalam regresi terhadap Y.")
    st.subheader("Tahapan PCR")
    st.markdown("1. Menentukan X (Q1–Q10) dan Y (Q15).\\n2. Menstandardisasi variabel prediktor.\\n3. Melakukan PCA untuk membentuk komponen utama.\\n4. Memilih komponen berdasarkan variasi yang dijelaskan.\\n5. Meregresikan komponen terpilih terhadap Q15.\\n6. Mengevaluasi model.")
    st.subheader("Apa yang ditunjukkan PCA?")
    st.write("PCA merangkum beberapa variabel X menjadi komponen baru yang saling tidak berkorelasi. Komponen dibentuk berdasarkan variasi pada X, tanpa menggunakan Y untuk menentukan arah komponen.")
    st.subheader("Evaluasi model PCR")
    metrics(PCR,["R²","MAE","MSE","RMSE"])
    st.caption("Adjusted R² = 0,2424. R² sebesar 0,2729 berarti model menjelaskan sekitar 27,29% variasi Q15 pada evaluasi yang dilaporkan.")
    st.subheader("Cross-validation 5-fold")
    metrics(PCR_CV,["R²","MAE","RMSE"])
    st.warning("R² rata-rata cross-validation sebesar 0,1361 lebih rendah daripada R² model 0,2729. Ini menunjukkan performa pada data validasi lebih rendah dan generalisasi model masih perlu diperhatikan.")
    st.subheader("Uji parsial komponen")
    st.write("PC1 memiliki koefisien 0,9545 dan p-value 0,001 sehingga signifikan pada taraf 5%. PC2–PC6 tidak signifikan secara parsial. PC1 menunjukkan hubungan positif yang signifikan dengan Q15 dalam model.")
    st.markdown('<div class="takeaway"><b>Inti PCR:</b> komponen dibentuk untuk merangkum variasi pada X, kemudian digunakan dalam regresi untuk memodelkan Q15.</div>',unsafe_allow_html=True)

elif page=="3. Partial Least Squares":
    st.header("Bagian 3 — Partial Least Squares (PLS)")
    st.write("PLS membentuk komponen laten dari X dengan mempertimbangkan hubungan antara X dan Y. Karena itu, pembentukan komponennya diarahkan agar relevan terhadap prediksi variabel respons.")
    st.subheader("Tahapan PLS")
    st.markdown("1. Menentukan prediktor X dan respons Y.\\n2. Menyiapkan data, termasuk standardisasi bila diperlukan.\\n3. Membentuk komponen laten dengan mempertimbangkan kovariasi X dan Y.\\n4. Menentukan jumlah komponen.\\n5. Membangun model regresi PLS.\\n6. Mengevaluasi hasil prediksi.")
    st.subheader("Apa yang ditunjukkan PLS?")
    st.markdown("- Komponen laten dibentuk dengan memperhatikan informasi X sekaligus keterkaitannya dengan Y.\\n- PLS mencari kombinasi prediktor yang berguna untuk menjelaskan atau memprediksi respons.\\n- Jumlah komponen perlu dipilih dan performa diuji pada data validasi atau pengujian.")
    st.subheader("Evaluasi model PLS")
    metrics(PLS,["R²","MAE","RMSE"])
    st.caption("Angka evaluasi PLS mengikuti angka perbandingan yang tersedia pada pembahasan sebelumnya.")
    st.markdown('<div class="takeaway"><b>Inti PLS:</b> komponen laten dibentuk dengan mempertimbangkan hubungan X–Y, sehingga pembentukan komponen lebih berorientasi pada respons yang diprediksi.</div>',unsafe_allow_html=True)

else:
    st.header("Perbandingan PCR dan PLS")
    df=pd.DataFrame({"Metode":["PCR","PLS"],"R²":[PCR["R²"],PLS["R²"]],"MAE":[PCR["MAE"],PLS["MAE"]],"RMSE":[PCR["RMSE"],PLS["RMSE"]]})
    st.dataframe(df.set_index("Metode").style.format("{:.4f}"),use_container_width=True)
    a,b=st.columns(2)
    with a:
        st.plotly_chart(px.bar(df,x="Metode",y="R²",text_auto=".4f",title="R² — lebih tinggi lebih baik"),use_container_width=True)
    with b:
        err=df.melt(id_vars="Metode",value_vars=["MAE","RMSE"],var_name="Metrik",value_name="Nilai")
        st.plotly_chart(px.bar(err,x="Metrik",y="Nilai",color="Metode",barmode="group",text_auto=".4f",title="Error — lebih rendah lebih baik"),use_container_width=True)
    st.subheader("Interpretasi")
    st.markdown("- PLS memiliki R² sedikit lebih tinggi: **0,2859** dibandingkan PCR **0,2729**.\\n- PCR memiliki MAE lebih rendah: **2,3846** dibandingkan PLS **2,4563**.\\n- PCR memiliki RMSE lebih rendah: **3,0019** dibandingkan PLS **3,0350**.")
    st.markdown('<div class="takeaway"><b>Kesimpulan:</b> tidak ada metode yang unggul mutlak pada seluruh metrik. PLS sedikit lebih baik dalam menjelaskan variasi Y berdasarkan R², sedangkan PCR sedikit lebih baik dalam menekan kesalahan prediksi berdasarkan MAE dan RMSE. Selisihnya relatif kecil.</div>',unsafe_allow_html=True)
    st.warning("Pastikan kedua metode dievaluasi dengan pembagian data dan prosedur validasi yang sama. Verifikasi kembali angka PLS dari notebook final sebelum presentasi.")

st.divider()
st.caption("Presentasi analisis dataset Magnolia")

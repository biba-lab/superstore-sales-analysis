# Superstore Sales Analysis — Data Analytics Project

## 📌 Overview
Questo progetto analizza il **Superstore Sales Dataset**, un dataset reale di vendite retail negli Stati Uniti.  
L’obiettivo è estrarre insight utili per il business attraverso:

- Analisi esplorativa dei dati (EDA)
- Visualizzazioni chiare e professionali
- Identificazione di pattern nelle vendite
- Studio dei clienti, prodotti e regioni

Il progetto è pensato per mostrare competenze da **Data Analyst** in un portfolio professionale.

---

## 🗂️ Struttura del progetto
- **data/** — dataset grezzi e puliti  
- **notebooks/** — analisi, grafici, insight  
- **src/** — funzioni modulari (pulizia, analisi, grafici)  
- **outputs/** — grafici finali, tabelle, report  
- **README.md** — documentazione del progetto  
- **requirements.txt** — librerie necessarie  

---

## 📊 Dataset
Il dataset contiene informazioni dettagliate su:

- **Ordini**: Order ID, Order Date, Ship Date, Ship Mode  
- **Clienti**: Customer ID, Customer Name, Segment  
- **Localizzazione**: City, State, Region  
- **Prodotti**: Category, Sub-Category, Product Name  
- **Vendite**: Sales  

Esempio di riga dal dataset:  
> “Order ID, Order Date, Ship Date, Ship Mode, Customer Name, Segment, City, State, Category, Sub-Category, Product Name, Sales”

---

## 🎯 Obiettivi dell’analisi
- Analizzare l’andamento delle vendite nel tempo  
- Identificare i prodotti più venduti e più redditizi  
- Studiare i segmenti di clienti  
- Analizzare le performance per regione e stato  
- Individuare pattern utili per decisioni strategiche  

---

## 🧹 Data Cleaning
Operazioni principali:

- Conversione delle date  
- Gestione dei valori mancanti  
- Creazione di nuove feature (anno, mese, giorno della settimana)  
- Controllo duplicati  
- Normalizzazione dei nomi delle colonne  

---

## 📈 Analisi Esplorativa (EDA)
L’analisi include:

- Distribuzione delle vendite  
- Vendite per categoria e sottocategoria  
- Vendite per regione e stato  
- Segmentazione dei clienti  
- Analisi dei prodotti ad alto valore  
- Relazione tra modalità di spedizione e vendite  

---

## 🛠️ Tecnologie utilizzate
- Python 3.x  
- Pandas, NumPy  
- Matplotlib, Seaborn  
- Jupyter Notebook  

---

## ⭐ Key Business Insights

L’analisi del dataset Superstore rivela pattern chiave utili per decisioni strategiche e ottimizzazione delle vendite.

### 🔹 1. Technology è la categoria più redditizia
La categoria *Technology* mostra vendite elevate e prodotti ad alto valore, come telefoni e accessori premium.  
Esempio dal dataset: “Cisco Small Business SPA 502G VoIP phone — 328.224 USD”.

### 🔹 2. La regione West domina le vendite
Città come Los Angeles, San Francisco e Seattle compaiono frequentemente con vendite elevate.  
Questo indica un mercato maturo e ricettivo a campagne mirate.

### 🔹 3. Alcuni prodotti generano vendite eccezionali
Prodotti come sedie ergonomiche, apparecchi tecnologici e accessori premium registrano valori molto alti.  
Esempio: “Safco Contoured Stacking Chairs — 190.72 USD”.

### 🔹 4. Il segmento Corporate ha un valore medio ordine più alto
I clienti Corporate tendono a generare ordini più consistenti rispetto a Consumer e Home Office.

### 🔹 5. I tempi di spedizione variano significativamente
La differenza tra *Order Date* e *Ship Date* evidenzia che alcune spedizioni richiedono diversi giorni.  
Ridurre i tempi di spedizione può migliorare la customer satisfaction.

### 🔹 6. Alcune città sono veri hotspot di vendita
New York City, Los Angeles, San Francisco e Chicago mostrano volumi elevati e frequenti ordini.

### 🔹 7. I prodotti tecnologici premium hanno ticket medio molto alto
Esempio: “JBL Micro Wireless Portable Bluetooth Speaker — 107.982 USD”.

Questi insight possono guidare strategie di marketing, pricing e ottimizzazione dell’inventario.

📊 Data Visualization
Questa sezione presenta tre visualizzazioni fondamentali per comprendere le dinamiche di vendita del dataset Superstore.
I grafici sono stati generati tramite Python (Matplotlib + Seaborn) e salvati nella cartella outputs/.

🟦 1. Sales by Category
Questo grafico mostra la distribuzione delle vendite tra le tre categorie principali: Furniture, Office Supplies e Technology.
È utile per identificare quali linee di prodotto generano il maggior fatturato.

Insight chiave: Technology risulta la categoria più redditizia.
<img width="800" height="500" alt="insight1_vendite_categoria" src="https://github.com/user-attachments/assets/acbe8cd4-18d0-4f28-9323-1215be3a1300" />


🟪 2. Top 10 Sub‑Categories by Sales
Questa visualizzazione mette in evidenza le sotto‑categorie con il volume di vendite più alto.
Permette di individuare i prodotti più performanti e le opportunità di investimento.

Insight chiave: Sedie, telefoni e apparecchiature tecnologiche dominano le vendite.
<img width="1000" height="600" alt="Vendite_sottocategoria" src="https://github.com/user-attachments/assets/15b51513-61c5-4b58-a683-34603a1fec7f" />


🔥 3. Correlation Heatmap
La heatmap mostra la correlazione tra le variabili numeriche del dataset.
È particolarmente utile per capire quali fattori influenzano maggiormente le vendite.

Insight chiave: Le variabili legate ai costi e agli sconti mostrano correlazioni significative.
<img width="800" height="600" alt="Heatmap_correlazione" src="https://github.com/user-attachments/assets/f0905eaa-791c-4d7b-aa30-bb41039549a0" />


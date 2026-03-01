# 🤖 AI/ML Research System for Antigravity IDE

---

## PROMPT FOR ANTIGRAVITY

Build a complete AI/ML research system in Antigravity IDE:

1. **Install:**
   ```
   !pip install ollama pdfplumber pandas numpy scikit-learn xgboost matplotlib seaborn
   ```

2. **Start Ollama:**
   ```
   ollama serve && ollama pull llama3
   ```

3. **Create file structure:**
   - `input/papers/` (PDF files)
   - `input/data/` (CSV files)
   - `src/*.py` modules
   - `main.py`

4. **Build modules:**
   - `data_loader.py` — Load CSV/Excel
   - `pdf_parser.py` — Extract PDF text
   - `text_analyzer.py` — Use Ollama to summarize
   - `feature_engineer.py` — Create material features
   - `models.py` — Train RF, XGBoost, NN
   - `reporter.py` — Generate report + charts

5. **Run:** `%run main.py`

6. **Get:** `results/summary.md`, `plots/*.png`, `predictions.csv`

---

## QUICK START

### Cell 1
```python
!pip install ollama pdfplumber pandas numpy scikit-learn xgboost matplotlib seaborn
```

### Cell 2
```python
import os
os.makedirs("input/papers", exist_ok=True)
os.makedirs("input/data", exist_ok=True)
os.makedirs("results/plots", exist_ok=True)
```

### Cells 3–8
Copy module codes from documentation

### Cell 9
```python
%run main.py
```

---

## EXPECTED OUTPUT

1. Console output showing each step
2. `results/summary.md` — Full research report
3. `results/plots/*.png` — All visualizations
4. `results/predictions.csv` — Model predictions
5. Console showing model comparison

---

## SAMPLE DATA TO TEST

Create `input/data/sample.csv`:

```csv
material,composition,structure,melting_point,band_gap,density,hardness
TiO2,Ti:33.3 O:66.6,Rutile,1843,3.2,4.23,6.5
ZnO,Zn:50 O:50,Wurtzite,1975,3.3,5.61,5.0
Fe2O3,Fe:70 O:30,Corundum,1565,2.2,5.24,5.5
```

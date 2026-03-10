# utils.py 
import torch
import pandas as pd
import numpy as np
import joblib
import json
from typing import List, Dict
from torch import nn
from sklearn.preprocessing import LabelEncoder, StandardScaler

# -------------------------------
# Config
# -------------------------------
DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")
MODEL_PATH = './models/tabtransformer_multihead.pt'
PREPROCESS_PATH = './models/preprocessor.joblib'
INV_MAPS_PATH = './models/inv_maps.json'
META_PATH = './models/model_meta.json'

categorical_cols = ['Age', 'Gender', 'Academic_Year', 'Current_CGPA', 'waiver_or_scholarship']
numerical_cols = ['PSS1', 'PSS2', 'PSS3', 'PSS4', 'PSS5', 'PSS6',
    'PSS7', 'PSS8', 'PSS9', 'PSS10', 'GAD1', 'GAD2', 'GAD3', 'GAD4', 'GAD5',
    'GAD6', 'GAD7', 'PHQ1', 'PHQ2', 'PHQ3', 'PHQ4', 'PHQ5', 'PHQ6', 'PHQ7',
    'PHQ8', 'PHQ9']
target_cols = ['Stress Label', 'Anxiety Label', 'Depression Label']

LABEL_TO_LEVEL = {
    'Stress Label': {
        'Low Stress': 'Ringan',
        'Moderate Stress': 'Sedang',
        'High Perceived Stress': 'Berat'
    },
    'Anxiety Label': {
        'Minimal Anxiety': 'Minimal',
        'Mild Anxiety': 'Ringan',
        'Moderate Anxiety': 'Sedang',
        'Severe Anxiety': 'Berat'
    },
    'Depression Label': {
        'No/Minimal Depression': 'Minimal',
        'Mild Depression': 'Ringan',
        'Moderate Depression': 'Sedang',
        'Moderately Severe Depression': 'Sedang–Berat',
        'Severe Depression': 'Berat'
    }
}

INPUT_MAPPINGS = {
    'usia': {
        '< 18': 'Below 18',
        '18-22': '18-22',
        '23-26': '23-26',
        '27-30': '27-30',
        '> 30': 'Above 30'
    },
    'jenis_kelamin': {
        'Laki-laki': 'Male',
        'Perempuan': 'Female',
        'Lebih suka tidak mengatakan': 'Prefer not to say'
    },
    'tahun_akademik': {
        'Tahun 1': 'First Year or Equivalent',
        'Tahun 2': 'Second Year or Equivalent',
        'Tahun 3': 'Third Year or Equivalent',
        'Tahun 4': 'Fourth Year or Equivalent',
        'Lainnya': 'Other'
    },
    'ipk': {
        '< 2.50': 'Below 2.50',
        '2.50 - 2.99': '2.50 - 2.99',
        '3.00 - 3.39': '3.00 - 3.39',
        '3.40 - 3.79': '3.40 - 3.79',
        '3.80 - 4.00': '3.80 - 4.00',
        'Lainnya': 'Other'
    },
    'beasiswa': {
        'Ya': 'Yes',
        'Tidak': 'No'
    }
}

# -------------------------------
# Model class 
# -------------------------------
class MultiHeadTabTransformer(nn.Module):
    def __init__(self, categories_cardinality: List[int], n_numeric: int, 
                embed_dim=16, n_heads=4, n_layers=2,
                dim_feedforward=128, hidden_dim=128, dropout=0.2, 
                target_dims=[3,4,6]):
        super().__init__()
        self.n_cat = len(categories_cardinality)
        self.embed_dim = embed_dim
        
        # Embeddings
        self.embeddings = nn.ModuleList([
            nn.Embedding(card, embed_dim) for card in categories_cardinality
        ])
        
        # Transformer
        encoder_layer = nn.TransformerEncoderLayer(
            d_model=embed_dim, 
            nhead=n_heads,
            dim_feedforward=dim_feedforward, 
            dropout=dropout, 
            activation='relu', 
            batch_first=True
        )
        self.transformer = nn.TransformerEncoder(encoder_layer, num_layers=n_layers)
        
        # Post projection
        self.post_proj = nn.Sequential(
            nn.Linear(embed_dim + n_numeric, hidden_dim),
            nn.ReLU(), 
            nn.Dropout(dropout)
        )
        
        # Trunk
        self.trunk = nn.Sequential(
            nn.Linear(hidden_dim, hidden_dim), 
            nn.ReLU(), 
            nn.Dropout(dropout)
        )
        
        # Heads
        self.heads = nn.ModuleList([
            nn.Linear(hidden_dim, out_dim) for out_dim in target_dims
        ])
        
        self._init_weights()
        
    def _init_weights(self):
        for emb in self.embeddings:
            nn.init.xavier_uniform_(emb.weight)
        for p in self.post_proj.parameters():
            if p.dim() > 1: 
                nn.init.xavier_uniform_(p)
        for p in self.trunk.parameters():
            if p.dim() > 1: 
                nn.init.xavier_uniform_(p)
        for h in self.heads:
            nn.init.xavier_uniform_(h.weight)
            
    def forward(self, x_cat: torch.LongTensor, x_num: torch.FloatTensor):
        # Embed categorical features
        emb_list = []
        for i, emb in enumerate(self.embeddings):
            col = x_cat[:, i]
            emb_vec = emb(col)
            emb_list.append(emb_vec.unsqueeze(1))
        
        if len(emb_list) > 0:
            emb_seq = torch.cat(emb_list, dim=1)  # (B, n_cat, embed_dim)
            transformed = self.transformer(emb_seq)
            pooled = transformed.mean(dim=1)  # mean pooling
        else:
            pooled = torch.zeros((x_num.size(0), self.embed_dim), device=x_num.device)
        
        # Concat with numeric
        x = torch.cat([pooled, x_num], dim=1)
        x = self.post_proj(x)
        x = self.trunk(x)
        
        # Multi-head outputs
        outs = [head(x) for head in self.heads]
        return outs

# -------------------------------
# Preprocessor class
# -------------------------------
class Preprocessor:
    def __init__(self, categorical_cols: List[str], numerical_cols: List[str]):
        self.categorical_cols = categorical_cols
        self.numerical_cols = numerical_cols
        self.label_encoders: Dict[str, LabelEncoder] = {}
        self.scaler: StandardScaler = None

    def transform(self, data: pd.DataFrame):
        """Transform data menggunakan encoder & scaler yang sudah di-fit"""
        # Categorical
        cat_arrays = []
        for col in self.categorical_cols:
            le = self.label_encoders[col]
            values = (
                data[col]
                .fillna("__NA__")
                .astype(str)
                .apply(lambda x: x if x in le.classes_ else "__UNK__")
                .values
            )
            cat_arrays.append(le.transform(values))
        
        if cat_arrays:
            X_cat = np.stack(cat_arrays, axis=1).astype(np.int64)
        else:
            X_cat = np.zeros((len(data), 0), dtype=np.int64)

        # Numerical
        if self.numerical_cols:
            X_num = self.scaler.transform(
                data[self.numerical_cols].fillna(0).astype(float).values
            ).astype(np.float32)
        else:
            X_num = np.zeros((len(data), 0), dtype=np.float32)

        return X_cat, X_num

# -------------------------------
# Load model & preprocessor & inv_maps
# -------------------------------
try:
    # Load preprocessor
    preprocessor_data = joblib.load(PREPROCESS_PATH)
    preprocessor = Preprocessor(
        categorical_cols=preprocessor_data['categorical_cols'],
        numerical_cols=preprocessor_data['numerical_cols']
    )
    preprocessor.label_encoders = preprocessor_data['label_encoders']
    preprocessor.scaler = preprocessor_data['scaler']
    
    # Load inverse maps
    with open(INV_MAPS_PATH, 'r') as f:
        inv_maps = json.load(f)
    
    # Load model metadata
    with open(META_PATH, 'r') as f:
        meta = json.load(f)
    target_dims = meta['target_dims']
    
    # Reconstruct model
    categories_cardinality = [
        len(le.classes_) for le in preprocessor.label_encoders.values()
    ]
    n_num = len(preprocessor.numerical_cols)
    
    model = MultiHeadTabTransformer(
        categories_cardinality=categories_cardinality, 
        n_numeric=n_num, 
        target_dims=target_dims
    )
    model.load_state_dict(torch.load(MODEL_PATH, map_location=DEVICE))
    model.to(DEVICE)
    model.eval()
    
    print("✅ Model loaded successfully!")
    
except Exception as e:
    raise RuntimeError(f"❌ Error loading model or artifacts: {e}")

# -------------------------------
# Helper: transform input
# -------------------------------
def transform_input(sample_data: dict):
    """Transform input dari form Streamlit ke format model"""
    # Map input ke bahasa Inggris
    mapped_data = {}
    for key, value in sample_data.items():
        if key in INPUT_MAPPINGS:
            mapped_data[key] = INPUT_MAPPINGS[key].get(value, value)
        else:
            mapped_data[key] = value
    
    # Build DataFrame
    df = pd.DataFrame([{
        'Age': mapped_data['usia'],
        'Gender': mapped_data['jenis_kelamin'],
        'Academic_Year': mapped_data['tahun_akademik'],
        'Current_CGPA': mapped_data['ipk'],
        'waiver_or_scholarship': mapped_data['beasiswa'],
        **{f'PSS{i+1}': mapped_data['stress_answers'][i] 
        for i in range(len(mapped_data['stress_answers']))},
        **{f'GAD{i+1}': mapped_data['anxiety_answers'][i] 
        for i in range(len(mapped_data['anxiety_answers']))},
        **{f'PHQ{i+1}': mapped_data['depression_answers'][i] 
        for i in range(len(mapped_data['depression_answers']))}
    }])
    
    # Transform menggunakan preprocessor
    X_cat, X_num = preprocessor.transform(df)
    
    return (
        torch.from_numpy(X_cat).long().to(DEVICE), 
        torch.from_numpy(X_num).float().to(DEVICE)
    )

# -------------------------------
# Predict function
# -------------------------------
def predict_mental_health(form_data: Dict) -> Dict:
    """
    Fungsi utama untuk prediksi kesehatan mental
    
    Args:
        form_data: Dictionary berisi data dari form Streamlit
        
    Returns:
        Dictionary berisi hasil prediksi (level & score)
    """
    try:
        # Transform input
        X_cat, X_num = transform_input(form_data)
        
        # Predict
        with torch.no_grad():
            outs = model(X_cat, X_num)
            # Hitung probabilities menggunakan softmax
            probs = [torch.softmax(out, dim=1).cpu().numpy()[0] for out in outs]
            preds = [np.argmax(prob) for prob in probs]
        
        # Map ke label teks
        pred_texts = {
            col: inv_maps[col][str(preds[i])] 
            for i, col in enumerate(target_cols)
        }
        
        # Map ke level dan skor
        result = {}
        for i, col in enumerate(target_cols):
            label = pred_texts[col]
            level = LABEL_TO_LEVEL[col].get(label, label)
            score = float(probs[i][preds[i]])  # Confidence score
            
            if col == 'Stress Label':
                result['stress_level'] = level
                result['stress_score'] = score
            elif col == 'Anxiety Label':
                result['anxiety_level'] = level
                result['anxiety_score'] = score
            elif col == 'Depression Label':
                result['depression_level'] = level
                result['depression_score'] = score
        
        return result
        
    except Exception as e:
        raise RuntimeError(f"Error during prediction: {str(e)}")
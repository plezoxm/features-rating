# face_rating_v4.py
import streamlit as st

st.set_page_config(page_title="Face Rating v4", layout="wide")
st.title("🔷 Face Rating Calculator v4")

# ---------------------------
# --- Feature mappings (same as before)
GROUPS = {
    "Symmetry": {
        "Eyes": {6:15,5:7.5,4:3.75,3:1.88,2:-4.5,1:-12.5},
        "Jaw": {6:15,5:7.5,4:3.75,3:1.88,2:-4.5,1:-12.5},
        "Ears": {6:9,5:4.5,4:2.25,3:1.13,2:-2.75,1:-7.5},
        "Nose": {6:7.5,5:3.75,4:1.88,3:0.94,2:-1.88,1:-5},
        "Lips": {6:2,5:1,4:0.5,3:0.25,2:-0.68,1:-1.5},
        "Eyebrows": {6:4,5:2,4:1,3:0.5,2:-0.94,1:-3},
    },
    "Eye Region": {
        "Periorbital darkening": {6:15,5:7.5,4:3.75,3:1.88,2:-4.5,1:-12.5,0:-25},
        "Eye shape": {6:15,5:7.5,4:3.75,3:1.88,2:-4.5,1:-12.5,0:-25},
        "Eyelid exposure": {6:9,5:4.5,4:2.25,3:1.13,2:-2.75,1:-7.5},
        "Eyelash length": {6:4.5,5:2.25,4:1.13,3:0.63,2:-1.13,1:-3.25},
        "Periorbital volume": {6:4.5,5:2.25,4:1.13,3:0.63,2:-1.13,1:-3.25},
        "Sclera whiteness": {6:4.5,5:2.25,4:1.13,3:0.63,2:-1.13,1:-3.25},
        "Iris size/color": {6:3,5:1.5,4:0.75,3:0.38,2:-0.75,1:-2.35},
        "Medial canthus": {6:3,5:1.5,4:0.75,3:0.38,2:-0.75,1:-2.35},
        "Scleral triangles": {6:2,5:1,4:0.5,3:0.25,2:-0.68,1:-1.5},
    },
    "Nose": {
        "Nose bulbosity": {6:12.5,5:6.25,4:3.13,3:1.88,2:-3.75,1:-10},
        "Nasal dorsum": {6:7.5,5:3.75,4:1.88,3:0.94,2:-1.88,1:-5},
        "Columella show": {6:4.5,5:2.25,4:1.13,3:0.63,2:-1.13,1:-3.25},
        "Nasal definition": {6:4.5,5:2.25,4:1.13,3:0.63,2:-1.13,1:-3.25},
        "Radix recession": {6:3,5:1.5,4:0.75,3:0.38,2:-0.94,1:-2.5},
    },
    "Mouth": {
        "Teeth alignment": {6:15,5:7.5,4:3.75,3:1.88,2:-7.5,1:-20,0:-65},
        "Teeth shade": {6:12.5,5:6.25,4:3.13,3:1.56,2:-6.25,1:-15,0:-40},
        "Lip fullness": {6:9,5:4.5,4:2.25,3:1.13,2:-2.75,1:-7.5},
        "Lip hydration": {6:9,5:4.5,4:2.25,3:1.13,2:-2.75,1:-7.5},
        "Upper tooth repose": {6:5,5:2.5,4:1.25,3:0.63,2:-1.25,1:-3.75},
        "Lip seal": {6:5,5:2.5,4:1.25,3:0.63,2:-1.25,1:-3.75},
        "Vermillion border": {6:4,5:2,4:1,3:0.5,2:-0.94,1:-3},
        "Labial commissure": {6:1,5:0,4:1,3:0.5,2:-0.94,1:-3},
        "Philtrum": {6:0,5:1,4:0.5,3:0.25,2:-0.68,1:-1.5},
        "Cupid’s bow": {6:2,5:1,4:0.5,3:0.25,2:-0.68,1:-1.5},
    },
    "Ears": {
        "Flared ears": {6:20,5:10,4:5,3:2.5,2:-6.25,1:-15,0:-40},
        "Ear size": {6:7.5,5:3.75,4:1.88,3:0.94,2:-1.88,1:-5},
    },
    "Skin": {
        "Skin quality": {6:40,5:20,4:10,3:5,2:-10,1:-40,0:-90},
        "Nasolabial folds": {6:10,5:5,4:2.5,3:1.25,2:-3.13,1:-8,0:-22.5},
        "Tear trough": {6:7.5,5:3.75,4:1.88,3:0.94,2:-1.88,1:-5},
        "Eyelid ptosis": {6:7.5,5:3.75,4:1.88,3:0.94,2:-1.88,1:-5},
        "Crow's feet": {6:5,5:2.5,4:1.25,3:0.63,2:-1.25,1:-3.75},
        "Frown lines": {6:5,5:2.5,4:1.25,3:0.63,2:-1.25,1:-3.75},
        "Forehead lines": {6:4,5:2,4:1,3:0.5,2:-0.94,1:-3},
        "Neck wrinkles": {6:4,5:2,4:1,3:0.5,2:-0.94,1:-3},
        "Cleft chin": {6:2,5:1,4:0.5,3:0.25,2:-0.68,1:-1.5},
        "Dimples": {6:2,5:1,4:0.5,3:0.25,2:-0.68,1:-1.5},
    },
    "Hair": {
        "Hair density": {6:50,5:25,4:12.5,3:6.25,2:3.13,1:-7.5,0:-22.5},
        "Eyebrow density": {6:25,5:12.5,4:6.25,3:3.13,2:1.56,1:-4.25,0:-11.34},
    },
}

# Calculate **real max points** automatically
MAX_POINTS = sum(max(tiers.values()) for group in GROUPS.values() for tiers in group.values())

st.sidebar.header("Select Feature Tiers")
feature_ratings = {}
for group, features in GROUPS.items():
    st.sidebar.subheader(group)
    for feat in features:
        min_t = min(features[feat].keys())
        max_t = max(features[feat].keys())
        default = max_t  # default max
        feature_ratings[feat] = st.sidebar.select_slider(
            feat, options=sorted(features[feat].keys()), value=default
        )

st.sidebar.header("Other Facial Scores")
facial_harmony = st.sidebar.slider("Facial Harmony (1–10)",1,10,5)
dimorphism = st.sidebar.slider("Facial Dimorphism (1–10)",1,10,5)
angularity = st.sidebar.slider("Angularity (1–10)",1,10,5)

# ---------------------------
# --- Calculations

category_scores = {}
total_points_obtained = 0
for group, features in GROUPS.items():
    cat_total = 0
    for feat, tiers in features.items():
        tier = feature_ratings[feat]
        cat_total += tiers.get(tier,0)
    category_scores[group] = cat_total
    total_points_obtained += cat_total

# Convert features total to 1–10 scale
feature_score_10 = max(0, min(10, round((total_points_obtained / MAX_POINTS)*10,1)))

# Weighted final score
final_score = (
    facial_harmony*0.32 + dimorphism*0.20 + angularity*0.20 + feature_score_10*0.28
)
final_score = round(final_score,1)

# ---------------------------
# --- Display (improved design)
st.subheader("Category Scores")
for cat, score in category_scores.items():
    st.progress(min(max(score/MAX_POINTS,0),1))
    st.metric(cat, f"{score:.2f}")

st.markdown("---")
st.subheader("Feature Total")
st.progress(min(max(total_points_obtained/MAX_POINTS,0),1))
st.metric("Features Score (1–10)", feature_score_10, delta=f"{total_points_obtained}/{MAX_POINTS} pts")

st.markdown("---")
st.subheader("Final Rating (Weighted)")
st.metric("Weighted Final Score", final_score, delta=f"(32% Harmony, 20% Dimorphism, 20% Angularity, 28% Features)")

st.markdown("---")
st.caption("Scores are calculated based on the tier values. Max feature points auto-calculated. Final rating is weighted based on your inputs.")

from flask import Blueprint, render_template, request
import pandas as pd
import joblib

from app.data import clusters_info

main = Blueprint('main', __name__)

features = [
    "visitNumber", "pageviews", "hits", "time_on_site",
    "bounces", "transactions", "transactionRevenue",
    "sessionQualityDim"
]
5
@main.route('/', methods=["GET", "POST"])
def home():
    cluster = None
    cluster_info = None
    input_data = {}

    if request.method == "POST":

        # 1️⃣ Lấy dữ liệu từ form
        input_data = {f: float(request.form.get(f, 0)) for f in features}

        # --- Load mô hình và scaler ---
        scaler = joblib.load("C:\\Users\\minhn\\Documents\\UTC\\PhanCumKhachHang\\app\\scaler.pkl")
        kmeans = joblib.load("C:\\Users\\minhn\\Documents\\UTC\\PhanCumKhachHang\\app\\kmeans.pkl")

        # --- Tạo DataFrame từ bản ghi mới ---
        new_df = pd.DataFrame([input_data])

        # --- Chỉ giữ các cột mà scaler đã dùng ---
        cols_for_scaler = scaler.feature_names_in_
        for col in cols_for_scaler:
            if col not in new_df.columns:
                new_df[col] = 0

        new_df = new_df[cols_for_scaler]

        # --- Chuẩn hóa dữ liệu ---
        new_scaled = scaler.transform(new_df)

        # --- Chỉ dùng các cột mà KMeans đã huấn luyện ---
        # KMeans chỉ mong 8 cột, lấy những cột đó:
        if hasattr(kmeans, "n_features_in_"):
            new_scaled = new_scaled[:, : kmeans.n_features_in_]

        # --- Dự đoán cụm ---
        cluster = kmeans.predict(new_scaled)[0]

        print("Bản ghi mới thuộc cụm:", cluster)

        # 5️⃣ Lấy thông tin cụm
        cluster_info = clusters_info[cluster]

    return render_template(
        "index.html",
        cluster=cluster,
        input_data=input_data,
        cluster_info=cluster_info
    )


@main.route('/clusters')
def clusters():
    return render_template('clusters.html', clusters=clusters_info)

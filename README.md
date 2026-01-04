# Phân cụm khách hàng với K Means

## Tech stack

- Python 3.13.3
- KMeans
- Flask 

## Run app

Tạo máy ảo python

```
python -m venv venv
```

Cài đặt thư viện

```
pip install Flask
```

## Cấu trúc dự án

```
project/
├── app/
│   ├── __init__.py       # Khởi tạo ứng dụng Flask
│   ├── routes.py         # Định nghĩa các route (URL)
│   ├── models.py         # Định nghĩa model cơ sở dữ liệu
│   ├── forms.py          # Xử lý các form
│   ├── templates/        # HTML template files
│   │   └── base.html     # Template cơ bản
│   ├── static/           # CSS, JavaScript, Images
│       ├── css/
│       ├── js/
│       └── images/
├── venv/                 # Môi trường ảo
├── app.py                # Entry point
├── requirements.txt      # Các thư viện cần thiết
├── config.py             # Cấu hình ứng dụng
```
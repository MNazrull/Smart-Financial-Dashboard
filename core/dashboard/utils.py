import pandas as pd
import numpy as np
import requests
from sklearn.linear_model import LinearRegression
from datetime import date, timedelta
from django.core.cache import cache # Penting untuk caching API
from .models import Transaction

def predict_exhaustion_days(user):
    # Ambil data pengeluaran (OUT) dalam 30 hari terakhir
    last_month = date.today() - timedelta(days=30)
    transactions = Transaction.objects.filter(
        user=user, 
        type='OUT', 
        date__gte=last_month
    ).values('date', 'amount')

    if not transactions:
        return None

    df = pd.DataFrame(transactions)
    # Grouping berdasarkan tanggal
    daily_spend = df.groupby('date')['amount'].sum().reset_index()
    
    # Ubah tanggal ke format angka (ordinal) untuk regresi
    daily_spend['date_ordinal'] = daily_spend['date'].apply(lambda x: x.toordinal())
    
    X = daily_spend[['date_ordinal']].values
    y = daily_spend['amount'].values.astype(float) # Pastikan tipe datanya float

    model = LinearRegression()
    model.fit(X, y)

    # Prediksi pengeluaran rata-rata harian
    avg_daily_spend = np.mean(y)
    
    # Ambil saldo sekarang (pastikan profile sudah dibuat)
    try:
        current_balance = float(user.profile.total_balance)
    except:
        return None
    
    if avg_daily_spend > 0:
        days_left = current_balance / avg_daily_spend
        return round(days_left)
    return None

def get_exchange_rate(from_curr, to_curr):
    cache_key = f"rate_{from_curr}_{to_curr}"
    cached_rate = cache.get(cache_key)
    
    if cached_rate:
        return cached_rate

    try:
        url = f"https://api.exchangerate-api.com/v4/latest/{from_curr}"
        response = requests.get(url, timeout=5)
        data = response.json()
        rate = data['rates'].get(to_curr, 1)
        
        # Simpan di cache selama 24 jam
        cache.set(cache_key, rate, 86400)
        return rate
    except Exception as e:
        print(f"Error fetching exchange rate: {e}")
        return 1
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Transaction
from .utils import predict_exhaustion_days, get_exchange_rate
from datetime import date, timedelta
from django.contrib.auth.decorators import login_required

@login_required
def dashboard_home(request):
    user = request.user
    
    # 1. Ambil data dasar
    all_transactions = Transaction.objects.filter(user=user)
    recent_transactions = all_transactions.order_by('-date')[:5]
    
    # 2. Hitung saldo secara manual (Dekripsi di level Python)
    balance = sum(t.amount for t in all_transactions if t.type == 'IN')
    expense = sum(t.amount for t in all_transactions if t.type == 'OUT')
    current_balance = balance - expense

    # 3. Prediksi & Kurs
    days_left = predict_exhaustion_days(user)
    rate = get_exchange_rate('IDR', 'USD')

    # 4. Data untuk Grafik
    labels = []
    data_points = []
    for i in range(6, -1, -1):
        day = date.today() - timedelta(days=i)
        labels.append(day.strftime('%d %b'))
        daily_sum = sum(t.amount for t in all_transactions if t.type == 'OUT' and t.date == day)
        data_points.append(float(daily_sum))

    # 5. Gabungkan semua ke dalam SATU context
    context = {
        'balance': current_balance,
        'balance_usd': float(current_balance) * rate,
        'days_left': days_left or "N/A",
        'chart_labels': labels,
        'chart_data': data_points,
        'rate': rate,
        'recent_transactions': recent_transactions,
    }
    
    return render(request, 'dashboard/index.html', context)
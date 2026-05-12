import csv
from rest_framework import viewsets, permissions, status
from rest_framework.decorators import api_view, permission_classes, authentication_classes
from rest_framework.authentication import SessionAuthentication, BasicAuthentication
from rest_framework.response import Response
from dashboard.models import Transaction, Category
from .serializers import TransactionSerializer
from dashboard.utils import get_exchange_rate, predict_exhaustion_days

class TransactionViewSet(viewsets.ModelViewSet):
    queryset = Transaction.objects.all()
    serializer_class = TransactionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Transaction.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

@api_view(['GET'])
@authentication_classes([SessionAuthentication, BasicAuthentication]) # Tambahkan ini agar bisa baca login dari browser/admin
@permission_classes([permissions.IsAuthenticated])
def dashboard_summary(request):
    user = request.user
    
    # Pengaman tambahan: Pastikan user benar-benar terautentikasi (bukan Anonymous)
    if not user.is_authenticated:
        return Response({"error": "Sesi login tidak ditemukan. Silakan login di /admin/"}, status=401)

    try:
        # Cek saldo dari profile, default 0 jika belum ada
        balance_idr = 0
        if hasattr(user, 'profile'):
            balance_idr = user.profile.total_balance
            
        rate = get_exchange_rate('IDR', 'USD')
        # Pastikan balance_idr dikonversi ke float sebelum dikali
        balance_usd = float(balance_idr) * rate
        
        days_left = predict_exhaustion_days(user)

        return Response({
            "balance_idr": balance_idr,
            "balance_usd": balance_usd,
            "prediction_days_left": days_left,
            "exchange_rate": rate
        })
    except Exception as e:
        return Response({"error": f"Gagal menghitung data: {str(e)}"}, status=500)

@api_view(['POST'])
@authentication_classes([SessionAuthentication, BasicAuthentication])
@permission_classes([permissions.IsAuthenticated])
def upload_csv(request):
    file = request.FILES.get('file')
    if not file:
        return Response({"error": "No file uploaded"}, status=status.HTTP_400_BAD_REQUEST)

    try:
        decoded_file = file.read().decode('utf-8').splitlines()
        reader = csv.DictReader(decoded_file)
        
        transactions_to_create = []
        for row in reader:
            transactions_to_create.append(Transaction(
                user=request.user,
                amount=row['amount'],
                description=row.get('description', ''),
                date=row['date'],
                type=row['type'],
            ))
        
        Transaction.objects.bulk_create(transactions_to_create)
        return Response({"message": f"Successfully imported {len(transactions_to_create)} transactions"}, status=status.HTTP_201_CREATED)
    
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
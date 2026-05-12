from django.urls import path, include
from rest_framework.routers import DefaultRouter
# Tambahkan import untuk fungsi upload_csv dan dashboard_summary
from .views import TransactionViewSet, upload_csv, dashboard_summary
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

# Router otomatis untuk ViewSet (CRUD Transactions)
router = DefaultRouter()
router.register(r'transactions', TransactionViewSet, basename='transaction')

urlpatterns = [
    # 1. Endpoint Manual (Function Based Views)
    path('dashboard-summary/', dashboard_summary, name='dashboard-summary'),
    path('upload-csv/', upload_csv, name='upload-csv'),

    # 2. Router Otomatis
    path('', include(router.urls)),

    # 3. Authentication (JWT)
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
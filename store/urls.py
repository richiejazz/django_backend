# store/urls.py
from django.urls import path
from .views import (
    # Auth Views
    CreateUser,
    ActivateAccountView,
    # Cart Views
    CartDetailView,
    CartAddItemView,
    CartDecrementItemView,
    CartRemoveItemView,
    # Order Views
    OrderCheckoutView,
    OrderHistoryListView,
    OrderDetailView,
)

urlpatterns = [
    # =========================================================================
    # STORE ACCOUNT & AUTHENTICATION
    # =========================================================================
    # http://127.0.0.1:8000/store/register/
    path("register/", CreateUser.as_view(), name="user-register"),
    # http://127.0.0.1:8000/store/verify/
    path("verify/", ActivateAccountView.as_view(), name="api-activate-account"),
    # =========================================================================
    # SHOPPING CART MANAGEMENT
    # =========================================================================
    # http://127.0.0.1:8000/store/getcart/
    path("getcart/", CartDetailView.as_view(), name="cart-detail"),
    # http://127.0.0.1:8000/store/addCartItem/
    path("addCartItem/", CartAddItemView.as_view(), name="cart-add"),
    # Fixed duplication: http://127.0.0.1:8000/store/decrementCartItem/12/
    path(
        "decrementCartItem/<int:item_id>/",
        CartDecrementItemView.as_view(),
        name="cart-decrement",
    ),
    # Fixed typo: http://127.0.0.1:8000/store/removeCartItem/12/
    path(
        "removeCartItem/<int:item_id>/",
        CartRemoveItemView.as_view(),
        name="cart-remove",
    ),
    # =========================================================================
    # ORDER INVOICING & CHECKOUT FLOW
    # =========================================================================
    # http://127.0.0.1:8000/store/checkout/
    path("checkout/", OrderCheckoutView.as_view(), name="order-checkout"),
    # http://127.0.0.1:8000/store/orders/
    path("orders/", OrderHistoryListView.as_view(), name="order-history-list"),
    # http://127.0.0.1:8000/store/orders/42/
    path("orders/<int:order_id>/", OrderDetailView.as_view(), name="order-detail"),
]

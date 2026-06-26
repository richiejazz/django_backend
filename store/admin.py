from django import forms
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.forms import UserCreationForm
from .models import (
    User as UserType,
    Order as OrderTypes,
    OrderedProduct as OrderproductTypes,
    Product_cart as ProductCartType,
)


# =========================================================================
# INTERNAL HELPER: CUSTOM USER CREATION FORM
# =========================================================================
class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = UserType
        fields = UserCreationForm.Meta.fields + (
            "name",
            "phone",
            "image",
            "is_verified",
        )


# =========================================================================
# 1. CUSTOM USER MANAGEMENT ADMIN
# =========================================================================
@admin.register(UserType)
class CustomUserAdmin(UserAdmin):
    add_form = CustomUserCreationForm
    list_display = (
        "id",
        "username",
        "email",
        "name",
        "phone",
        "is_verified",
        "is_staff",
    )
    list_filter = ("is_verified", "is_staff", "is_superuser", "is_active")
    search_fields = ("username", "email", "name", "phone")
    ordering = ("-id",)

    fieldsets = UserAdmin.fieldsets + (
        ("Custom Profile Meta", {"fields": ("name", "phone", "image", "is_verified")}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Custom Profile Meta", {"fields": ("name", "phone", "image", "is_verified")}),
    )


# =========================================================================
# 2. SHOPPING CART LINE ITEMS (With created_at restored!)
# =========================================================================
@admin.register(ProductCartType)
class ProductCartAdmin(admin.ModelAdmin):
    # MATCHED: 'created_at' is now a real field on your model, so this is 100% valid
    list_display = ("id", "cart", "product", "size", "quantity", "created_at")
    list_filter = ("created_at",)
    search_fields = ("cart__user__username", "product__name")


# =========================================================================
# 3. ORDER INLINE MANAGERS
# =========================================================================
class OrderProductInline(admin.TabularInline):
    model = OrderproductTypes
    extra = 0
    readonly_fields = ("product", "quantity", "price_at_purchase")
    can_delete = False


# =========================================================================
# 4. MASTER ORDER CONTROL INVOICE ADMIN (Matched to Property Rules)
# =========================================================================
@admin.register(OrderTypes)
class OrderAdmin(admin.ModelAdmin):
    # MATCHED: Displays 'user_email' dynamically via your model property
    list_display = ("id", "user", "user_email", "status", "total_price", "created_at")
    list_filter = ("status", "created_at")

    # MATCHED: Uses 'user__email' to query the true database table column
    search_fields = ("id", "user__username", "user__email")

    # MATCHED: Removed 'user_email' from here to prevent property configuration exceptions
    readonly_fields = ("created_at", "updated_at")
    ordering = ("-created_at",)

    inlines = [OrderProductInline]

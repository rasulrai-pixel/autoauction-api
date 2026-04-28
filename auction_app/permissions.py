from rest_framework.permissions import BasePermission, SAFE_METHODS


def is_in_group(user, group_name):
    return user.is_authenticated and user.groups.filter(name=group_name).exists()


class IsAdminRole(BasePermission):
    """
    Доступ только для администратора.
    """

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and (request.user.is_staff or request.user.is_superuser)
        )


class IsSellerRole(BasePermission):
    """
    Доступ только для продавца.
    """

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and is_in_group(request.user, 'seller')
        )


class IsBuyerRole(BasePermission):
    """
    Доступ только для покупателя.
    """

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and is_in_group(request.user, 'buyer')
        )


class IsOwnerOrAdmin(BasePermission):
    """
    Доступ владельцу объекта или администратору.
    """

    def has_object_permission(self, request, view, obj):
        if request.user.is_staff or request.user.is_superuser:
            return True

        if hasattr(obj, 'seller'):
            return obj.seller == request.user

        if hasattr(obj, 'buyer'):
            return obj.buyer == request.user

        if hasattr(obj, 'car'):
            return obj.car.seller == request.user

        return False
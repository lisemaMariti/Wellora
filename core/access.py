from django.contrib.auth.decorators import user_passes_test

def staff_required(view):
    def allowed(user):
        return user.is_authenticated and (user.is_superuser or (hasattr(user,'profile') and user.profile.role in ('ADMIN','STAFF')))
    return user_passes_test(allowed, login_url='login')(view)

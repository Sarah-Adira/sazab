from django.urls import path
from . import admin_views

app_name = "core_admin"

urlpatterns = [
    # ========== احراز هویت ==========
    path("login/", admin_views.admin_login, name="login"),
    path("logout/", admin_views.admin_logout, name="logout"),
    path("login/operator/", admin_views.operator_login, name="operator_login"),
    path("login/expert/", admin_views.expert_login, name="expert_login"),

    # ========== داشبوردها ==========
    path("", admin_views.dashboard, name="dashboard"),
    path("operator/", admin_views.operator_home, name="operator_home"),
    path("expert/", admin_views.expert_dashboard, name="expert_dashboard"),

    # ========== پنل اپراتور - صفحات تخصصی ==========
    path('operator/profile/', admin_views.operator_profile, name='operator_profile'),
    path('operator/change-password/', admin_views.operator_change_password, name='operator_change_password'),
    path('operator/add-feature/', admin_views.operator_add_feature, name='operator_add_feature'),
    path('operator/my-features/', admin_views.operator_my_features, name='operator_my_features'),
    path('operator/tafsili/', admin_views.operator_submit_tafsili, name='operator_tafsili'),

    path('operator/momayezi/', admin_views.operator_submit_momayezi, name='operator_momayezi'),

    # ========== پنل اپراتور - جریان کاری جدید ==========
    path('operator/select-plan/', admin_views.operator_select_plan, name='operator_select_plan'),
    path('operator/submit-tafsili/', admin_views.operator_submit_tafsili, name='operator_submit_tafsili'),

    path('operator/submit-momayezi/', admin_views.operator_submit_momayezi, name='operator_submit_momayezi'),
    path('operator/my-plans/', admin_views.operator_my_plans, name='operator_my_plans'),
    path('operator/revise-plan/<uuid:plan_id>/', admin_views.operator_revise_plan, name='operator_revise_plan'),

    # ========== پنل کارشناس - مشاهده اطلاعات ثبت شده ==========
    path('expert/tafsili-list/', admin_views.expert_tafsili_list, name='expert_tafsili_list'),

    path('expert/momayezi-list/', admin_views.expert_momayezi_list, name='expert_momayezi_list'),

    # ========== پنل کارشناس - جریان کاری جدید ==========
    path('expert/pending-plans/', admin_views.expert_pending_plans, name='expert_pending_plans'),
    path('expert/review-plan/<uuid:plan_id>/', admin_views.expert_review_plan, name='expert_review_plan'),
    path('expert/revised-plans/', admin_views.expert_revised_plans, name='expert_revised_plans'),
    path('expert/approved-plans/', admin_views.expert_approved_plans, name='expert_approved_plans'),

    # ========== مدیریت کاربران (ادمین) ==========
    path("add-operator/", admin_views.add_operator, name="add_operator"),
    path("add-expert/", admin_views.add_expert, name="add_expert"),
    path("edit-user/<int:user_id>/", admin_views.edit_user, name="edit_user"),
    path("delete-user/<int:user_id>/", admin_views.delete_user, name="delete_user"),
    path("toggle-status/<int:user_id>/", admin_views.toggle_user_status, name="toggle_status"),
    path("change-role/<int:user_id>/<str:role>/", admin_views.change_role, name="change_role"),

    # ========== عملیات گروهی و خروجی ==========
    path("bulk-action/", admin_views.bulk_action, name="bulk_action"),
    path("export-csv/", admin_views.export_users_csv, name="export_csv"),

    # ========== پروفایل و تنظیمات ==========
    path("profile/", admin_views.profile, name="profile"),
    path("settings/", admin_views.settings_view, name="settings"),
    path("logs/", admin_views.view_logs, name="logs"),

    # ========== API ==========
    path("api/search/", admin_views.search_users_api, name="search_api"),
    path('check-session/', admin_views.check_session, name='check_session'),
    path('check-user-role/', admin_views.check_user_role, name='check_user_role'),
    path('check-role/', admin_views.check_role_redirect, name='check_role'),

    # ========== ویژگی‌های نقشه و قطعات ==========
    path("feature-detail/<int:feature_id>/", admin_views.feature_detail_api, name="feature_detail_api"),
    path("update-feature-status/<int:feature_id>/", admin_views.update_feature_status, name="update_feature_status"),
    path("export-geojson/", admin_views.export_geojson, name="export_geojson"),

    # ========== خروجی CSV ==========
    path('export-final-csv/', admin_views.export_final_csv, name='export_final_csv'),
    path('export-final-detailed-csv/', admin_views.export_final_detailed_csv, name='export_final_detailed_csv'),

    # ========== آمار پیشرفته ==========
    path('expert/stats/', admin_views.expert_stats_dashboard, name='expert_stats'),
    path('expert/plan-detail/<uuid:plan_id>/', admin_views.expert_plan_detail_api, name='expert_plan_detail_api'),
    path('expert/update-plan-status/<uuid:plan_id>/', admin_views.expert_update_plan_status, name='expert_update_plan_status'),
    path('expert/plan-detail/<uuid:plan_id>/', admin_views.expert_plan_detail_api, name='expert_plan_detail_api'),
    path('expert/update-plan-status/<uuid:plan_id>/', admin_views.expert_update_plan_status, name='expert_update_plan_status'),
    path('profile/', admin_views.profile, name='profile'),  # برای ادمین
    path('operator/profile/', admin_views.operator_profile_view, name='operator_profile'),
    path('expert/profile/', admin_views.expert_profile_view, name='expert_profile'),
    path('expert/profile/', admin_views.expert_profile_view, name='expert_profile'),
    path('operator/profile/', admin_views.operator_profile_view, name='operator_profile'),
    path('profile/', admin_views.profile, name='profile'),  # برای ادمین
    path('operator/', admin_views.operator_home, name='operator_home'),
    path('operator/dashboard/', admin_views.operator_dashboard, name='operator_dashboard'),  # اضافه کنید
#    path('operator/map/', admin_views.operator_map, name='operator_map'),
    path('logout/', admin_views.admin_logout, name='admin_logout'),  # اضافه کنید
    path('logout/', admin_views.admin_logout, name='logout'),  # هر دو نام
]
import sys
from PySide6.QtWidgets import QApplication

from ui.welcome_window import WelcomeDialog
from core.profile_manager import ProfileManager
from platform.paths import get_app_data_dir

def run():
    app = QApplication(sys.argv)

    # load profile
    data_dir = get_app_data_dir("Ritmoo")
    profile = ProfileManager(data_dir)

    if profile.is_first_launch():
        dialog = WelcomeDialog()
        if dialog.exec():
            profile.create_profile(dialog.username)
        else:
            sys.exit(0)


    # temp
    print(f"Active user:{profile.get_active_profile()}")
    app.exec()

run()
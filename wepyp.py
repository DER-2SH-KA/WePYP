from PyQt6 import QtWidgets, QtGui, QtCore
from PyQt6.QtWidgets import QApplication, \
    QMainWindow, QLabel, QPushButton, QComboBox, \
    QLineEdit, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt
import sys, sqlite3, os, json, pyperclip, variables
from json import loads, dump
from pyperclip import copy


# Create or restore Settings.json
def create_settings_file(_path):
    with open(variables.settings_path, "w", encoding=variables.encoding_type) as settingsFile:
        variables.data
        dump(variables.data, settingsFile, indent=4)
        settingsFile.close()
        print("JSON Settings was created and ready!")


# Method for edit Settings params.
def write_json_settings(_path, _local, _theme, _after_read):
    try:
        with open(_path, "w", encoding=variables.encoding_type) as sFile:
            if str(_after_read["local"]) != str(_local):
                _after_read["local"] = str(_local)

            if str(_after_read["theme"]) != str(_theme):
                _after_read["theme"] = str(_theme)
            dump(_after_read, sFile, indent=4)
            sFile.close()
    except Exception as ex:
        print("Error on settings edit step!")
        print(ex)


# Universal method for reading json.
def read_json(_path):
    try:
        with open(_path, "r", encoding=variables.encoding_type) as file:
            deserialization = loads(file.read())
            file.close()
            return deserialization
    except Exception as ex:
        os.remove(_path)
        print("Error on read user step!")
        print(ex)


# Class of program.
class EnterMenuGraphic(object):
    def __init__(self):
        print("Start class Graphic")
        super(EnterMenuGraphic, self).__init__()

        # Values.
        self.user_login_name = ""
        self.user_id = ""

        # Colors.
        self.colors_local()

        # Start App.
        enter_app = QApplication(sys.argv)
        enter_app.setWindowIcon(QtGui.QIcon(variables.icon_path))

        # Interface Fonts.
        self.font_h = QFont()
        self.font_h.setFamily(variables.font)
        self.font_h.setPointSize(16)

        self.font_t = QFont()
        self.font_t.setFamily(variables.font)
        self.font_t.setPointSize(14)

        self.font_p = QFont()
        self.font_p.setFamily(variables.font)
        self.font_p.setPointSize(12)

        self.font_i = QFont()
        self.font_i.setFamily(variables.font)
        self.font_i.setPointSize(10)

        # Start Enter Window.
        self.enter_window()

        # Safe exit.
        sys.exit(enter_app.exec())

    def colors_local(self):
        # Read Settings file and set values.
        start_read_json = read_json(variables.settings_path)
        print(start_read_json)
        if str(start_read_json["theme"]) == "Light":
            self.bg_color = "#ededed"
            self.text_color = "#000"
            self.bg_btn_color = "#dbdbdb"
            self.spec_text_color = "#121212"
            self.border_color = "#3d3d3d"
            self.text_btn_color = "#000"
            self.bg_inp_color = "#fff"
            self.text_inp_color = "#000"
        elif str(start_read_json["theme"]) == "Dark":
            self.bg_color = "#2a2a2a"
            self.text_color = "#d1d1d1"
            self.bg_btn_color = "#353535"
            self.spec_text_color = "#f2f2f2"
            self.bg_inp_color = "#fff"
            self.border_color = "#8c8c8c"
            self.text_btn_color = "#d1d1d1"
            self.bg_inp_color = "#262626"
            self.text_inp_color = "#d1d1d1"
        else:
            print("Settings File error!")

        if str(start_read_json["local"]) == "en":
            self.Enter_Title = "Welcome!"
            self.Settings_Title = "Settings"
            self.Main_Menu_Title = "Menu"
            self.Add_Title = "Add"
            self.Search_Title = "Search"
            self.Edit_Title = "Edit"
            self.Export_Title = "Export"
            self.Profile_Title = "Profile"
            self.Help_Title = "Help"
            self.UnLogin_text = "UnLogin"
            self.account_text = "Account"
            self.welcome_etext_text = "Welcome to WePYP!"
            self.advice_etext_text = "Enter your information!"
            self.e_login_text_text = "Login:"
            self.e_password_text_text = "Password:"
            self.e_enter_button_text = "Sign In"
            self.e_register_button_text = "Sign Up"
            self.exit_button_text = "Exit"
            self.e_settings_button_text = "Settings"
            self.error_text_empty = "Write login and password!"
            self.error_text_spaces = "Do not use spaces!"
            self.error_text_incorrect_data = "Incorrect password!"
            self.error_text_same_logins = "This user is Exist!"
            self.error_text_user_is_not_exist = "User is not Exist!"
            self.error_text_same_accounts = "This account is Exist!"
            self.error_text_enter_source = "Choose or create new Source!"
            self.error_text_choose_account = "Choose account!"
            self.error_no_changes = "No Changes"
            self.done = "Done!"
            self.settings_light_theme = "Light"
            self.settings_dark_theme = "Dark"
            self.save_button = "Save"
            self.back_text = "Back"
            self.settings_local_text = "Language:"
            self.settings_theme_text = "Theme:"
            self.main_menu_text = "MENU"
            self.source_text = "Source:"
            self.search_choice_account_text = "Choice:"
            self.copy_text = "Copy"
            self.copied_text = "Copied!"
            self.watch_text = "Watch"
            self.choose_text = "Choose"
            self.edit_text = "Edit"
            self.delete_text = "Delete"
            self.edit_text = "Edit:"
            self.nothing = "--Nothing--"
            self.help = ('    Welcome. WePYP is a program that saves your passwords and gives you access to view, edit and\n'
                                    'delete them.\n    Main functions:\n'
                                    'ADD - adding a new password to your account.\n'
                                    'SEARCH - view and copy the password if you forgot it.\n'
                                    'EDIT - change and delete information of one entry from your list. \n'
                                    'PROFILE - allows you to change the username and password of your account.\n'
                                    'EXPORT - creates a text file with all your data in the root folder of the program.\n'
                               'UnLogin - Log out / Change account.\n')
            self.warning = "Warning!"
            self.accept_delete_one = "Delete user and passwords."
            self.accept_delete_two = "Are you sure?"
        elif str(start_read_json["local"]) == "ru":
            self.Enter_Title = "Привет!"
            self.Settings_Title = "Настройки"
            self.Main_Menu_Title = "Меню"
            self.Add_Title = "Добавить"
            self.Search_Title = "Поиск"
            self.Edit_Title = "Изменить"
            self.Export_Title = "Экспорт"
            self.Profile_Title = "Профиль"
            self.UnLogin_text = "Покинуть"
            self.Help_Title = "Помощь"
            self.account_text = "Пользователь"
            self.welcome_etext_text = "Рады вас видеть в WePYP!"
            self.advice_etext_text = "Введите ваши данные!"
            self.e_login_text_text = "Логин:"
            self.e_password_text_text = "Пароль:"
            self.e_enter_button_text = "Войти"
            self.e_register_button_text = "Регистрация"
            self.exit_button_text = "Выйти"
            self.e_settings_button_text = "Настройки"
            self.error_text_empty = "Заполните все поля!"
            self.error_text_spaces = "Не используйте пробелы!"
            self.error_text_incorrect_data = "Неверный пароль!"
            self.error_text_same_logins = "Такой пользователь существует!"
            self.error_text_user_is_not_exist = "Пользователя не существует!"
            self.error_text_same_accounts = "Такой аккаунт уже существует!"
            self.error_text_choose_account = "Выберите аккаунт!"
            self.error_no_changes = "Без изменений"
            self.done = "Успешно!"
            self.error_text_enter_source = "Введите или выберите ресурс!"
            self.settings_light_theme = "Светлая"
            self.settings_dark_theme = "Тёмная"
            self.save_button = "Сохранить"
            self.back_text = "Назад"
            self.settings_local_text = "Язык:"
            self.settings_theme_text = "Тема:"
            self.main_menu_text = "МЕНЮ"
            self.source_text = "Ресурс:"
            self.search_choice_account_text = "Выбрать:"
            self.copy_text = "Копировать"
            self.copied_text = "Скопировано!"
            self.watch_text = "Посмотреть"
            self.delete_text = "Удалить"
            self.edit_text = "Изм:"
            self.choose_text = "Выбрать"
            self.nothing = "--Ничего--"
            self.help = ('    Здравствуйте. WePYP - это программа, которая хранит ваши пароли, а также можно\n'
                                    'посмотреть, изменить или удалить их.\n    Основные функции:\n'
                                    'Добавить - добавляет новый пароль на ваш аккаунт.\n'
                                    'Поиск - посмотреть свой пароль от ресурса, если вы его забыли.\n'
                                    'Изменить - изменить или удалить одну из ваших существующих записей.\n'
                                    'Профиль - изменить Логин или Пароль вашей записи для входа.\n'
                                    'Экспорт - создаёт текстовый файл в корневой папке программы.\n'
                               'Покинуть - выйти из учётной записи на меню авторизации.\n')
            self.warning = "Внимание!"
            self.accept_delete_one = "Удалить учётную запись и пароли."
            self.accept_delete_two = "Вы уверены?"

    # From Enter Menu to Main Window.
    def from_e_to_m_window(self):
        print("From Enter to Main")
        self.main_window()
        self.e_window.close()

    # From Main Window to Enter Menu.
    def from_m_to_e_window(self):
        print("UnLogin")
        self.enter_window()
        self.m_window.close()

    # From Settings to Enter
    def from_settings_to_enter(self):
        self.enter_window()
        self.settings_window.close()

    # From Add Menu to Main Menu.
    def from_ad_to_m(self):
        print("From Add to Main")
        self.main_window()
        self.add_window.close()

    # From Search Menu to Main Menu.
    def from_sea_to_m(self):
        self.main_window()
        self.search_window.close()

    # From Edit Menu to Main Menu.
    def from_edit_to_m(self):
        print("From Edit to Main")
        self.main_window()
        self.edit_window.close()

    # From Profile Menu to Main Window.
    def from_profile_to_m(self):
        self.main_window()
        self.profile_window.close()

    # From Help Menu to Main Window.
    def from_help_to_m(self):
        self.main_window()
        self.help_window.close()

    # From Warning to Profile.
    def from_warning_to_profile(self):
        self.m_profile_ui()
        self.warning_window.close()

    # Create Label.
    def create_label(self,  text, font, x, y):
        print("def create_label :: Start")
        self.label = QLabel()
        self.label.setText(str(text))
        self.label.setFont(font)
        if x != 0 and y != 0:
            self.label.setFixedSize(int(x), int(y))
        else:
            self.label.adjustSize()
        print("def create_label :: End")
        return self.label

    # Create Push Button.
    def create_push_button(self, text, font, x, y, command):
        print("def create_push_button :: Start")
        self.button = QPushButton()
        self.button.setText(str(text))
        self.button.setFont(font)
        if x != 0 and y != 0:
            self.button.setFixedSize(int(x), int(y))
        else:
            self.button.adjustSize()
        self.button.clicked.connect(command)
        print("def create_push_button :: End")
        return self.button

    # Create Line Edit.
    def create_line_edit(self, font, x, y):
        print("def create_line_edit :: Start")
        self.line_edit = QLineEdit()
        self.line_edit.setFont(font)
        if x != 0 and y != 0:
            self.line_edit.setFixedSize(int(x), int(y))
        else:
            self.line_edit.adjustSize()
        print("def create_line_edit :: End")
        return self.line_edit

    # Create Combo Box.
    def create_combo_box(self, font, x, y, items):
        print("def create_combo_box :: Start")
        self.combo_box = QComboBox()
        self.combo_box.setFont(font)
        if items != "none":
            self.combo_box.addItems(items)
        if x != 0 and y != 0:
            self.combo_box.setFixedSize(int(x), int(y))
        else:
            self.combo_box.adjustSize()
        print("def create_combo_box :: End")
        return self.combo_box

    # Enter menu UI.
    def enter_window(self):
        print("Enter window")

        # Create a new workplace and window.
        self.e_window = QMainWindow()
        self.e_window.setStyleSheet(f"background-color: {self.bg_color};")
        self.e_window.setWindowTitle(self.Enter_Title)
        self.e_window.setFixedSize(300, 270)

        # Main Enter_Window Settings.
        e_widget = QWidget(self.e_window)

        main_layout = QVBoxLayout()

        content_lines_grid_layout = QGridLayout()
        content_lines_grid_layout.setSpacing(0)
        content_buttons_grid_layout = QGridLayout()
        content_buttons_grid_layout.setVerticalSpacing(10)

        welcome_etext = self.create_label(text=self.welcome_etext_text, font=self.font_h, x=0, y=0)
        welcome_etext.setStyleSheet(f"color: {self.text_color};")

        advice_etext = self.create_label(text=self.advice_etext_text, font=self.font_p, x=0, y=0)
        advice_etext.setStyleSheet(f"color: {self.spec_text_color};"
                                   "margin-bottom: 10px;")

        e_login_text = self.create_label(text=self.e_login_text_text, font=self.font_t, x=68, y=31)
        e_login_text.setStyleSheet(f"color: {self.text_color};")

        e_password_text = self.create_label(text=self.e_password_text_text, font=self.font_t, x=120, y=31)
        e_password_text.setStyleSheet(f"color: {self.text_color};")

        self.e_login_input = self.create_line_edit(font=self.font_i, x=150, y=26)
        self.e_login_input.setStyleSheet(f"background-color: {self.bg_inp_color};"
                                        "border-radius: 4px;"
                                        f"border: 1px solid {self.border_color};"
                                        "margin-left: 15px;"
                                        f"color: {self.text_inp_color};")

        self.e_password_input = self.create_line_edit(font=self.font_i, x=150, y=26)
        self.e_password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.e_password_input.setStyleSheet(f"background-color: {self.bg_inp_color};"
                                           "border-radius: 4px;"
                                           f"border: 1px solid {self.border_color};"
                                           "margin-left: 15px;"
                                           f"color: {self.text_inp_color};")

        self.e_error_text = self.create_label(text=" ", font=self.font_p, x=300, y=21)
        self.e_error_text.setStyleSheet("color: red;")
        self.e_error_text.setAlignment(Qt.AlignmentFlag.AlignCenter)

        e_enter_button = self.create_push_button(text=self.e_enter_button_text, font=self.font_t, x=135, y=35,
                                                 command=self.e_login)
        e_enter_button.setStyleSheet(f"background-color: {self.bg_btn_color};"
                                      f"border: 2px solid {self.border_color};"
                                      "border-radius: 6px;"
                                         f"color: {self.text_btn_color};")

        e_register_button = self.create_push_button(text=self.e_register_button_text, font=self.font_t, x=135,
                                                    y=35, command=self.e_sign_up)
        e_register_button.setStyleSheet(f"background-color: {self.bg_btn_color};"
                                         f"border: 2px solid {self.border_color};"
                                         "border-radius: 6px;"
                                            f"color: {self.text_btn_color};")

        e_exit_button = self.create_push_button(text=self.exit_button_text, font=self.font_t, x=135,
                                                    y=35, command=self.e_window.close)
        e_exit_button.setStyleSheet(f"background-color: {self.bg_btn_color};"
                                      "border-radius: 6px;"
                                      f"border: 2px solid {self.border_color};"
                                      "padding: 0px;"
                                      f"color: {self.text_btn_color};")

        e_settings_button = self.create_push_button(text=self.e_settings_button_text, font=self.font_t, x=135,
                                                    y=35, command=self.e_setting_ui)
        e_settings_button.setStyleSheet(f"background-color: {self.bg_btn_color};"
                                           "border-radius: 6px;"
                                           f"border: 2px solid {self.border_color};"
                                           "padding: 0px;"
                                           f"color: {self.text_btn_color};")

        content_lines_grid_layout.addWidget(e_login_text, 0, 0)
        content_lines_grid_layout.addWidget(self.e_login_input, 0, 1)
        content_lines_grid_layout.addWidget(e_password_text, 1, 0)
        content_lines_grid_layout.addWidget(self.e_password_input, 1, 1)

        content_buttons_grid_layout.addWidget(e_enter_button, 0, 0)
        content_buttons_grid_layout.addWidget(e_register_button, 0, 1)
        content_buttons_grid_layout.addWidget(e_exit_button, 1, 0)
        content_buttons_grid_layout.addWidget(e_settings_button, 1, 1)

        main_layout.addWidget(welcome_etext, alignment=Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(advice_etext, alignment=Qt.AlignmentFlag.AlignCenter)
        main_layout.addLayout(content_lines_grid_layout)
        main_layout.addWidget(self.e_error_text, alignment=Qt.AlignmentFlag.AlignCenter)
        main_layout.addLayout(content_buttons_grid_layout)

        e_widget.setLayout(main_layout)

        self.e_window.setCentralWidget(e_widget)

        self.e_window.show()

    # Enter menu Sign In.
    def e_login(self):
        print("eLogin start...")
        exist_login = False
        correct = False
        e_login_value = self.e_login_input.text()
        e_password_value = self.e_password_input.text()

        # If not Empty lines.
        if len(e_login_value) > 0 and \
                len(e_password_value) > 0:
            print("eLogin after '> 0'")
            # Count logins from DataBase.db.
            with sqlite3.connect(variables.DataBase_Enter_Name) as e_lsql:
                e_lsql_cursor = e_lsql.cursor()
                e_lsql_cursor.execute("""SELECT count(login) FROM info;""")
                amount_e_login = e_lsql_cursor.fetchall()
                for _login in amount_e_login:
                    count_of_logins = int(_login[0])
                # If DataBase.db is Empty.
                if count_of_logins == 0:
                    self.e_error_text.setText(self.error_text_user_is_not_exist)
                    print("User is not exist!")
                # If DataBase.db is not Empty.
                else:
                    print("Login if List is not Empty...")
                    try:
                        # Check DataBase.db on same Login and Password.
                        e_lsql_cursor.execute(f"""SELECT login, password FROM info;""")
                        fetch = e_lsql_cursor.fetchall()
                        print(fetch)

                        for _user in fetch:
                            if str(_user[0]) == str(e_login_value) and str(_user[1]) != str(e_password_value):
                                exist_login = True
                                correct = False
                                print("Incorrect password")
                                break
                            elif str(_user[0]) == str(e_login_value) and str(_user[1]) == str(e_password_value):
                                exist_login = True
                                correct = True
                                print("Correct Data")
                                break

                        # If user Enter into Program (True and True).
                        if exist_login and correct:
                            print("True & True")
                            e_lsql_cursor.execute(f"""
                            SELECT userID 
                            FROM info 
                            WHERE login == '{str(e_login_value)}'
                            ;""")

                            end_step_to_find_id_and_enter = e_lsql_cursor.fetchall()

                            for _user in end_step_to_find_id_and_enter:
                                print("Good job!")
                                self.user_login_name = str(e_login_value)
                                self.user_id = str(_user[0])
                            # If user.list is not Exist.
                            if not os.path.isfile(f"{str(self.user_id)}.db"):
                                with sqlite3.connect(f"{str(self.user_id)}.db") as sql:
                                    cursor = sql.cursor()

                                    cursor.execute("""
                                    CREATE TABLE info 
                                    (
                                    userID INTEGER PRIMARY KEY AUTOINCREMENT, 
                                    login TEXT NOT NULL, 
                                    password TEXT NOT NULL,
                                    source TEXT NOT NULL
                                    )
                                    ;""")
                                    sql.commit()
                                self.from_e_to_m_window()
                            else:
                                self.from_e_to_m_window()

                        # If incorrect password (True and False).
                        elif exist_login and not correct:
                            print("True & False")
                            self.e_error_text.setText(self.error_text_incorrect_data)
                            print("Incorrect password!")

                        # User is not Exist (False and False).
                        elif not exist_login and not correct:
                            print("False & False")
                            self.e_error_text.setText(self.error_text_user_is_not_exist)
                            print("User is not Exist!")
                        else:
                            print("bag")

                    except Exception as ex:
                        self.e_error_text.setText(self.error_text_user_is_not_exist)
                        print("Error on try to find user step!")
                        print(ex)
        else:
            print("Login or password bar is empty!")
            self.e_error_text.setText(self.error_text_empty)

    def e_sign_up(self):
        print("eSign_Up start...")
        e_login_value = str(self.e_login_input.text())
        e_password_value = str(self.e_password_input.text())

        if " " in e_login_value or " " in e_password_value:
            print("Sign Up :: Do not use space!")
            self.e_error_text.setText(self.error_text_spaces)
        else:
            # Check on Empty lines.
            if len(e_login_value) > 0 and \
                    len(e_password_value) > 0:
                # Count logins from DataBase.db
                with sqlite3.connect(variables.DataBase_Enter_Name) as e_regsql:
                    e_regsql_cursor = e_regsql.cursor()
                    e_regsql_cursor.execute("""SELECT count(login) FROM info;""")
                    amount_elogin = e_regsql_cursor.fetchall()
                    for _login in amount_elogin:
                        count_of_logins = int(_login[0])
                    # If DataBase.db is Empty.
                    if count_of_logins == 0:
                        print("If DataBase is Empty...")

                        e_regsql_cursor.execute(f"""
                        INSERT INTO info 
                        (login, password) 
                        VALUES (?, ?)
                        ;""", (str(e_login_value), str(e_password_value)))
                        e_regsql.commit()
                        print("New User was Added!")

                        e_regsql_cursor.execute(f"""
                        SELECT userID, 
                        login FROM info 
                        WHERE login == '{str(e_login_value)}'
                        ;""")

                        e_reg_search_id = e_regsql_cursor.fetchall()
                        for _user in e_reg_search_id:
                            self.user_id = str(_user[0])
                            self.user_login_name = str(_user[1])
                        print(f"User Login = {self.user_login_name}; ID = {self.user_id}")
                        # If User.list is not Exist.
                        if not os.path.isfile(f"{str(self.user_id)}.db"):
                            with sqlite3.connect(f"{str(self.user_id)}.db") as sql:
                                cursor = sql.cursor()

                                cursor.execute("""
                                CREATE TABLE info 
                                (
                                userID INTEGER PRIMARY KEY AUTOINCREMENT, 
                                login TEXT NOT NULL, 
                                password TEXT NOT NULL,
                                source TEXT NOT NULL
                                )
                                ;""")
                                sql.commit()
                        self.from_e_to_m_window()
                    # If DataBase has some Users.
                    else:
                        print("Sign Up if DataBase is not Empty...")
                        try:
                            check_on_same = 0
                            print("Get All Logins")
                            e_regsql_cursor.execute("""SELECT login FROM info;""")
                            list_of_logins = e_regsql_cursor.fetchall()

                            print("For all Logins")
                            # Check on same Login.
                            for _login in list_of_logins:
                                if str(_login[0]) == str(e_login_value):
                                    self.e_error_text.setText(self.error_text_same_logins)
                                    print("User with this login is exist!")
                                    break
                                else:
                                    check_on_same += 1

                            print("Check on Same Logins...")
                            # If didn`t find same Login.
                            if len(list_of_logins) == check_on_same:
                                print("Already to add new user...")

                                e_regsql_cursor.execute("""
                                INSERT INTO info 
                                (login, password) 
                                VALUES 
                                (?, ?)
                                ;""", (str(e_login_value), str(e_password_value)))

                                e_regsql.commit()
                                print("New User was Added!")

                                e_regsql_cursor.execute(f"""
                                SELECT userID FROM info 
                                WHERE login == '{str(e_login_value)}'
                                ;""")

                                reg_user_ids = e_regsql_cursor.fetchall()
                                for _id in reg_user_ids:
                                    self.user_id = str(_id[0])
                                    self.user_login_name = str(e_login_value)
                                # If User.list is not Exist.
                                with sqlite3.connect(f"{str(self.user_id)}.db") as sql:
                                    cursor = sql.cursor()

                                    cursor.execute("""CREATE TABLE IF NOT EXISTS info 
                                    (
                                    userID INTEGER PRIMARY KEY AUTOINCREMENT, 
                                    login TEXT NOT NULL, 
                                    password TEXT NOT NULL,
                                    source TEXT NOT NULL
                                    )
                                    ;""")
                                    sql.commit()
                                    self.from_e_to_m_window()
                        except Exception as ex:
                            print("Error on Get All Logins step!")
                            print(ex)
            else:
                print("Login or password bar is empty!")
                self.e_error_text.setText(self.error_text_empty)

    # Settings Menu UI.
    def e_setting_ui(self):
        settings_combo_box_theme_list = list()
        settings_combo_box_language_list = list()
        for_settings_combox = read_json(variables.settings_path)

        if str(for_settings_combox["local"]) == "en":
            settings_combo_box_language_list = ["English", "Русский"]
        elif str(for_settings_combox["local"]) == "ru":
            settings_combo_box_language_list = ["Русский", "English"]

        if str(for_settings_combox["theme"]) == "Light":
                settings_combo_box_theme_list = [self.settings_light_theme, self.settings_dark_theme]
        elif str(for_settings_combox["theme"]) == "Dark":
            settings_combo_box_theme_list = [self.settings_dark_theme, self.settings_light_theme]


        self.settings_window = QMainWindow()
        self.settings_window.setWindowTitle(self.Settings_Title)
        self.settings_window.setFixedSize(225, 115)
        self.settings_window.setStyleSheet(f"background-color: {self.bg_color};")

        settings_widget = QWidget(self.settings_window)

        settings_grid_layout = QGridLayout()
        settings_grid_layout.setSpacing(5)
        settings_grid_layout.setHorizontalSpacing(10)

        settings_local_text = self.create_label(text=self.settings_local_text, font=self.font_t, x=96, y=26)
        settings_local_text.setStyleSheet(f"color: {self.text_color}")

        settings_theme_text = self.create_label(text=self.settings_theme_text, font=self.font_t, x=76, y=26)
        settings_theme_text.setStyleSheet(f"color: {self.text_color}")

        self.settings_local_combo_box = self.create_combo_box(font=self.font_p, x=100, y=26,
                                                              items=settings_combo_box_language_list)
        self.settings_local_combo_box.setStyleSheet(f"background-color: {self.bg_btn_color};"
                                            "border-radius: 4px;"
                                            f"border: 1px solid {self.border_color};"
                                            "padding: 0px;"
                                            f"color: {self.text_btn_color};")

        self.settings_theme_combo_box = self.create_combo_box(font=self.font_p, x=100, y=26,
                                                              items=settings_combo_box_theme_list)
        self.settings_theme_combo_box.setStyleSheet(f"background-color: {self.bg_btn_color};"
                                            "border-radius: 4px;"
                                            f"border: 1px solid {self.border_color};"
                                            "padding: 0px;"
                                            f"color: {self.text_btn_color};")

        settings_back_button = self.create_push_button(text=self.back_text, font=self.font_p, x=100, y=26,
                                                       command=self.from_settings_to_enter)
        settings_back_button.setStyleSheet(f"background-color: {self.bg_btn_color};"
                                        f"border: 1px solid {self.border_color};"
                                       "border-radius: 6px;"
                                           f"color: {self.text_color};")

        settings_save_button = self.create_push_button(text=self.save_button, font=self.font_p, x=100, y=26,
                                                       command=self.settings_logic)
        settings_save_button.setStyleSheet(f"background-color: {self.bg_btn_color};"
                                        f"border: 1px solid {self.border_color};"
                                        "border-radius: 6px;"
                                        f"color: {self.text_color};")

        settings_grid_layout.addWidget(settings_local_text, 0, 0, alignment=Qt.AlignmentFlag.AlignLeft)
        settings_grid_layout.addWidget(self.settings_local_combo_box, 0, 1)
        settings_grid_layout.addWidget(settings_theme_text, 1, 0, alignment=Qt.AlignmentFlag.AlignLeft)
        settings_grid_layout.addWidget(self.settings_theme_combo_box, 1, 1)
        settings_grid_layout.addWidget(settings_back_button, 2, 0)
        settings_grid_layout.addWidget(settings_save_button, 2, 1)

        settings_widget.setLayout(settings_grid_layout)
        self.settings_window.setCentralWidget(settings_widget)

        self.settings_window.show()
        self.e_window.close()

    # Settings Menu main logic.
    def settings_logic(self):
        local_choice = self.settings_local_combo_box.currentText()
        theme_choice = self.settings_theme_combo_box.currentText()
        if str(local_choice) == "Русский":
            local_choice_edited = "ru"
        elif str(local_choice) == "English":
            local_choice_edited = "en"

        if str(theme_choice) == "Светлая":
            theme_choice = "Light"
        elif str(theme_choice) == "Тёмная":
            theme_choice = "Dark"

        settings_result = read_json(variables.settings_path)
        if not os.path.isfile(variables.settings_path):
            create_settings_file(variables.settings_path)
        write_json_settings(variables.settings_path, local_choice_edited, theme_choice, settings_result)
        self.colors_local()

        self.enter_window()
        self.settings_window.close()

    # Main Window UI.
    def main_window(self):
        print("Main Window")

        self.m_window = QMainWindow()
        self.m_window.setFixedSize(280, 240)
        self.m_window.setWindowTitle(self.Main_Menu_Title)
        self.m_window.setStyleSheet(f"background-color: {self.bg_color};")

        m_account_text = QLabel(self.m_window)
        m_account_text.setText(f"{self.account_text}: {str(self.user_login_name)}")
        m_account_text.setGeometry(10, 5, 260, 21)
        m_account_text.setFont(self.font_p)
        m_account_text.setStyleSheet(f"color: {self.text_color};"
                                         f"background-color: {self.bg_btn_color};"
                                         f"border: 1px solid {self.border_color};")

        m_menu_text = QLabel(self.m_window)
        m_menu_text.setText(self.main_menu_text)
        m_menu_text.setFont(self.font_h)
        m_menu_text.setGeometry(110, 26, 69, 26)
        m_menu_text.setStyleSheet(f"color: {self.text_color};")


        m_add_button = QPushButton(self.m_window)
        m_add_button.setText(self.Add_Title)
        m_add_button.setGeometry(15, 55, 120, 35)
        m_add_button.setFont(self.font_t)
        m_add_button.setStyleSheet(f"background-color: {self.bg_btn_color};"
                                         f"border: 1px solid {self.border_color};"
                                         "border-radius: 6px;"
                                        f"color: {self.text_color};")
        m_add_button.clicked.connect(self.m_add_ui)

        m_search_button = QPushButton(self.m_window)
        m_search_button.setText(self.Search_Title)
        m_search_button.setGeometry(143, 55, 120, 35)
        m_search_button.setFont(self.font_t)
        m_search_button.setStyleSheet(f"background-color: {self.bg_btn_color};"
                                         f"border: 1px solid {self.border_color};"
                                         "border-radius: 6px;"
                                        f"color: {self.text_color};")
        m_search_button.clicked.connect(self.m_search_ui)

        m_edit_button = QPushButton(self.m_window)
        m_edit_button.setText(self.Edit_Title)
        m_edit_button.setGeometry(15, 100, 120, 35)
        m_edit_button.setFont(self.font_t)
        m_edit_button.setStyleSheet(f"background-color: {self.bg_btn_color};"
                                         f"border: 1px solid {self.border_color};"
                                         "border-radius: 6px;"
                                        f"color: {self.text_color};")
        m_edit_button.clicked.connect(self.m_edit_ui)

        m_export_button = QPushButton(self.m_window)
        m_export_button.setText(self.Export_Title)
        m_export_button.setGeometry(143, 100, 120, 35)
        m_export_button.setFont(self.font_t)
        m_export_button.setStyleSheet(f"background-color: {self.bg_btn_color};"
                                         f"border: 1px solid {self.border_color};"
                                         "border-radius: 6px;"
                                        f"color: {self.text_color};")
        m_export_button.clicked.connect(self.m_export)

        m_profile_info = QPushButton(self.m_window)
        m_profile_info.setText(self.Profile_Title)
        m_profile_info.setFont(self.font_t)
        m_profile_info.setGeometry(15, 145, 120, 35)
        m_profile_info.setStyleSheet(f"background-color: {self.bg_btn_color};"
                                     f"border: 1px solid {self.border_color};"
                                     "border-radius: 6px;"
                                     f"color: {self.text_color};")
        m_profile_info.clicked.connect(self.m_profile_ui)

        m_help_button = QPushButton(self.m_window)
        m_help_button.setText(self.Help_Title)
        m_help_button.setGeometry(143, 145, 120, 35)
        m_help_button.setFont(self.font_t)
        m_help_button.setStyleSheet(f"background-color: {self.bg_btn_color};"
                                         f"border: 1px solid {self.border_color};"
                                         "border-radius: 6px;"
                                        f"color: {self.text_color};")
        m_help_button.clicked.connect(self.m_help_ui)

        m_un_login_button = QPushButton(self.m_window)
        m_un_login_button.setText(self.UnLogin_text)
        m_un_login_button.setGeometry(15, 190, 120, 35)
        m_un_login_button.setFont(self.font_t)
        m_un_login_button.setStyleSheet(f"background-color: {self.bg_btn_color};"
                                        f"border: 1px solid {self.border_color};"
                                        "border-radius: 6px;"
                                        f"color: {self.text_color};")
        m_un_login_button.clicked.connect(self.from_m_to_e_window)

        m_exit_button = QPushButton(self.m_window)
        m_exit_button.setText(self.exit_button_text)
        m_exit_button.setGeometry(143, 190, 120, 35)
        m_exit_button.setFont(self.font_t)
        m_exit_button.setStyleSheet(f"background-color: {self.bg_btn_color};"
                                    f"border: 1px solid {self.border_color};"
                                    "border-radius: 6px;"
                                    f"color: {self.text_color};")
        m_exit_button.clicked.connect(self.m_exit)

        self.m_window.show()

    # Add Menu UI.
    def m_add_ui(self):
        print("Add")
        self.add_window = QMainWindow()
        self.add_window.setWindowTitle(self.Add_Title)
        self.add_window.setFixedSize(310, 240)
        self.add_window.setStyleSheet(f"background-color: {self.bg_color};")

        add_widget = QWidget(self.add_window)

        add_main_vertical_layout = QVBoxLayout()
        add_main_vertical_layout.setSpacing(0)

        add_login_password_grid_layout = QGridLayout()
        add_login_password_grid_layout.setHorizontalSpacing(5)
        add_source_combo_box_and_inline = QHBoxLayout()
        add_source_combo_box_and_inline.setSpacing(10)
        add_buttons_layout = QHBoxLayout()
        add_buttons_layout.setSpacing(5)

        add_account_text = self.create_label(text=f"{self.account_text}: {str(self.user_login_name)}",
                                             font=self.font_p, x=290, y=21)
        add_account_text.setStyleSheet(f"background-color: {self.bg_btn_color};"
                                        f"border: 1px solid {self.border_color};"
                                        f"color: {self.text_color};"
                                       "padding-top: 3px;"
                                       "padding-bottom: 3px;")

        add_menu_text = self.create_label(text=self.Add_Title, font=self.font_t, x=110, y=26)
        add_menu_text.setStyleSheet(f"color: {self.text_color};")
        add_menu_text.setAlignment(Qt.AlignmentFlag.AlignCenter)

        add_login_text = self.create_label(text=self.e_login_text_text, font=self.font_t, x=80, y=31)
        add_login_text.setStyleSheet(f"color: {self.text_color};")

        add_password_text = self.create_label(text=self.e_password_text_text, font=self.font_t, x=91, y=31)
        add_password_text.setStyleSheet(f"color: {self.text_color};")

        add_source_text = self.create_label(text=self.source_text, font=self.font_t, x=71, y=31)
        add_source_text.setStyleSheet(f"color: {self.text_color};")

        self.add_login_input_line = self.create_line_edit(font=self.font_i, x=150, y=26)
        self.add_login_input_line.setStyleSheet(f"background-color: {self.bg_inp_color};"
                                           "border-radius: 4px;"
                                           f"border: 1px solid {self.border_color};"
                                           "padding: 0px;"
                                           f"color: {self.text_inp_color};")

        self.add_password_input_line = self.create_line_edit(font=self.font_i, x=150, y=26)
        self.add_password_input_line.setStyleSheet(f"background-color: {self.bg_inp_color};"
                                           "border-radius: 4px;"
                                           f"border: 1px solid {self.border_color};"
                                           "padding: 0px;"
                                           f"color: {self.text_inp_color};")

        self.add_combo_box = self.create_combo_box(font=self.font_p, x=130, y=26, items="none")
        self.add_combox_update()
        self.add_combo_box.clear()
        self.add_combo_box.addItems(self.points)
        self.add_combo_box.setStyleSheet(f"background-color: {self.bg_btn_color};"
                                       "border-radius: 4px;"
                                       f"border: 1px solid {self.border_color};"
                                       "padding: 0px;"
                                       f"color: {self.text_btn_color};")

        self.add_source_input_line = self.create_line_edit(font=self.font_i, x=140, y=26)
        self.add_source_input_line.setStyleSheet(f"background-color: {self.bg_inp_color};"
                                           "border-radius: 4px;"
                                           f"border: 1px solid {self.border_color};"
                                           "padding: 0px;"
                                           f"color: {self.text_inp_color};")

        self.add_error_text = self.create_label(text=" ", font=self.font_p, x=300, y=26)
        self.add_error_text.setStyleSheet("color: red;")
        self.add_error_text.setAlignment(Qt.AlignmentFlag.AlignCenter)

        add_back_button = self.create_push_button(text=self.back_text, font=self.font_t, x=140, y=31, command=self.from_ad_to_m)
        add_back_button.setStyleSheet(f"background-color: {self.bg_btn_color};"
                                         f"border: 1px solid {self.border_color};"
                                         "border-radius: 6px;"
                                        f"color: {self.text_color};")

        add_new_account_button = self.create_push_button(text=self.Add_Title, font=self.font_t, x=145, y=31, command=self.add_logic)
        add_new_account_button.setStyleSheet(f"background-color: {self.bg_btn_color};"
                                         f"border: 1px solid {self.border_color};"
                                         "border-radius: 6px;"
                                        f"color: {self.text_color};")

        add_login_password_grid_layout.addWidget(add_login_text, 0, 0, \
                                                 alignment=Qt.AlignmentFlag.AlignLeft)
        add_login_password_grid_layout.addWidget(self.add_login_input_line, 0, 1, \
                                                 alignment=Qt.AlignmentFlag.AlignRight)
        add_login_password_grid_layout.addWidget(add_password_text, 1, 0, \
                                                 alignment=Qt.AlignmentFlag.AlignLeft)
        add_login_password_grid_layout.addWidget(self.add_password_input_line, 1, 1, \
                                                 alignment=Qt.AlignmentFlag.AlignRight)

        add_source_combo_box_and_inline.addWidget(self.add_combo_box)
        add_source_combo_box_and_inline.addWidget(self.add_source_input_line)

        add_buttons_layout.addWidget(add_back_button)
        add_buttons_layout.addWidget(add_new_account_button)

        add_main_vertical_layout.addWidget(add_account_text, alignment=Qt.AlignmentFlag.AlignLeft)
        add_main_vertical_layout.addWidget(add_menu_text, alignment=Qt.AlignmentFlag.AlignCenter)
        add_main_vertical_layout.addLayout(add_login_password_grid_layout)
        add_main_vertical_layout.addWidget(add_source_text, alignment=Qt.AlignmentFlag.AlignCenter)
        add_main_vertical_layout.addLayout(add_source_combo_box_and_inline)
        add_main_vertical_layout.addWidget(self.add_error_text, alignment=Qt.AlignmentFlag.AlignCenter)
        add_main_vertical_layout.addLayout(add_buttons_layout)

        add_widget.setLayout(add_main_vertical_layout)

        self.add_window.setCentralWidget(add_widget)

        self.add_window.show()
        self.m_window.close()

    # Add Combo Box Update.
    def add_combox_update(self):
        start_source_list = [self.nothing]
        points_source_list = list()
        with sqlite3.connect(f"{str(self.user_id)}.db") as add_sql:
            add_sql_cursor = add_sql.cursor()

            add_sql_cursor.execute("""SELECT source FROM info ORDER BY source ASC;""")
            sources_list = add_sql_cursor.fetchall()
            print(sources_list)

            for _source in sources_list:
                if len(sources_list) > 0:
                    if str(_source[0]) not in points_source_list:
                        points_source_list.append(str(_source[0]))
        points_source_list.sort()

        if len(points_source_list) != 0:
            self.points = start_source_list + points_source_list
        else:
            self.points = start_source_list

    # Add Menu Main logic.
    def add_logic(self):
        print("Add logic start")
        s = " "

        add_login = str(self.add_login_input_line.text())
        add_password = str(self.add_password_input_line.text())
        add_source_combox = str(self.add_combo_box.currentText())
        add_source = str(self.add_source_input_line.text())

        if s in add_login or s in add_password or s in add_source or s in add_source_combox:
            print("Add - Logic :: Do not use spaces!")
            self.add_error_text.setFixedSize(300, 26)
            self.add_error_text.setText(self.error_text_spaces)
            self.add_error_text.setStyleSheet("color: red;")
        else:
            if len(add_login) > 0 and len(add_password) > 0:
                print("Already to work in Add...")
                # Add_source
                if str(add_source_combox) == str(self.points[0]) and len(add_source) != 0:
                    print("Use a add_source...")
                    add_final_source = str(add_source)

                    self.add_login_new_account(str(self.user_id), str(add_login),
                                               str(add_final_source), str(add_password))

                    self.add_combox_update()
                    self.add_combo_box.clear()
                    self.add_combo_box.addItems(self.points)

                # Add_source_combox
                elif str(add_source_combox) != str(self.points[0]):
                    print("Use a add_source_combox...")
                    add_final_source = str(add_source_combox)

                    self.add_login_new_account(str(self.user_id), str(add_login),
                                               str(add_final_source), str(add_password))

                    self.add_combox_update()
                    self.add_combo_box.clear()
                    self.add_combo_box.addItems(self.points)
                else:
                    self.add_error_text.setText(self.error_text_enter_source)
                    self.add_error_text.setFixedSize(300, 26)
                    self.add_error_text.setStyleSheet("color: red;")
            else:
                self.add_error_text.setText(self.error_text_empty)
                self.add_error_text.setFixedSize(300, 26)
                self.add_error_text.setStyleSheet("color: red;")
                print("Fill in all the fields!")

    # Add Menu logic to add new Account into Base.
    def add_login_new_account(self, _id, _ad_login, _ad_source, _ad_password):
        print("Add Login New Account...")
        check_on_same = False
        with sqlite3.connect(f"{str(_id)}.db") as sql:
            cursor = sql.cursor()
            cursor.execute("""SELECT login, source, password FROM info;""")
            result = cursor.fetchall()
            print(result)

            for _account in result:
                if len(result) != "0":
                    print("Add List is not Empty...")
                    # Try to find Same Login and Source.
                    if str(_account[0]) == str(_ad_login) and str(_account[1]) == str(_ad_source):
                        check_on_same = True
                        break
                else:
                    break
            # Check_on_same = False.
            if not check_on_same:
                print("Add New Account...")
                cursor.execute("""
                INSERT INTO info 
                (login, password, source) 
                VALUES 
                (?, ?, ?);""", (str(_ad_login), str(_ad_password), str(_ad_source)))
                sql.commit()
                print("New Account was Added!")
                self.add_error_text.setFixedSize(300, 26)
                self.add_error_text.setText(self.done)
                self.add_error_text.setStyleSheet("color: green;")

                self.add_login_input_line.setText("")
                self.add_password_input_line.setText("")
                self.add_source_input_line.setText("")

            else:
                self.add_error_text.setFixedSize(300, 26)
                self.add_error_text.setText(self.error_text_same_accounts)
                self.add_error_text.setStyleSheet("color: red;")
                print("Found same login and source!")

    # Search Menu UI.
    def m_search_ui(self):
        print("Search")
        edit_combo_box_list = [self.nothing]

        with sqlite3.connect(f"{self.user_id}.db") as sql:
            cursor = sql.cursor()
            cursor.execute("""SELECT login, source FROM info ORDER BY source ASC;""")
            result = cursor.fetchall()
            print(result)
            if len(result) != 0:
                print("Begin to work with not empty list combo box edit menu.")
                for _account in result:
                    if str(_account[0]) not in edit_combo_box_list:
                        edit_combo_box_list.append(str(_account[0] + " " + _account[1]))
            else:
                print("Begin to work with empty combo box edit menu.")

        self.search_window = QMainWindow()
        self.search_window.setWindowTitle(self.Search_Title)
        self.search_window.setFixedSize(465, 220)
        self.search_window.setStyleSheet(f"background-color: {self.bg_color};")

        search_widget = QWidget(self.search_window)

        search_main_vertical_layout = QVBoxLayout()
        search_main_vertical_layout.setSpacing(10)

        search_choice_account_layout = QHBoxLayout()
        search_choice_account_layout.setSpacing(10)
        search_password_layout = QHBoxLayout()
        search_password_layout.setSpacing(10)
        search_buttons_layout = QHBoxLayout()
        search_buttons_layout.setSpacing(10)

        search_account_text = self.create_label(text=f"{self.account_text}: {str(self.user_login_name)}",
                                            font=self.font_p, x=450, y=21)
        search_account_text.setStyleSheet(f"background-color: {self.bg_btn_color};"
                                        f"border: 1px solid {self.border_color};"
                                        f"color: {self.text_color};")

        search_menu_text = self.create_label(text=self.Search_Title, font=self.font_h, x=100, y=26)
        search_menu_text.setText(self.Search_Title)
        search_menu_text.setFont(self.font_h)
        search_menu_text.setFixedSize(100, 26)
        search_menu_text.setStyleSheet(f"color: {self.text_color};")
        search_menu_text.setAlignment(Qt.AlignmentFlag.AlignCenter)

        search_choice_text = self.create_label(text=self.search_choice_account_text, font=self.font_t, x=150, y=20)
        search_choice_text.setStyleSheet(f"color: {self.text_color};")

        self.search_account_combo_box = self.create_combo_box(font=self.font_p, x=270, y=26, items=edit_combo_box_list)
        self.search_account_combo_box.setStyleSheet(f"background-color: {self.bg_btn_color};"
                                                  "border-radius: 4px;"
                                                  f"border: 1px solid {self.border_color};"
                                                  f"color: {self.text_btn_color};")

        search_password_text = self.create_label(text=self.e_password_text_text, font=self.font_t, x=93, y=20)
        search_password_text.setStyleSheet(f"color: {self.text_color};")

        self.search_password_output_line = self.create_line_edit(font=self.font_i, x=270, y=26)
        self.search_password_output_line.setStyleSheet(f"background-color: {self.bg_inp_color};"
                                           "border-radius: 4px;"
                                           f"border: 1px solid {self.border_color};"
                                           f"color: {self.text_inp_color};")
        self.search_password_output_line.setDisabled(True)

        self.search_error_text = self.create_label(text=" ", font=self.font_p, x=465, y=21)
        self.search_error_text.setAlignment(Qt.AlignmentFlag.AlignCenter)

        search_back_button = self.create_push_button(text=self.back_text, font=self.font_t, x=138,
                                                     y=31, command=self.from_sea_to_m)
        search_back_button.setStyleSheet(f"background-color: {self.bg_btn_color};"
                                       f"border: 1px solid {self.border_color};"
                                       "border-radius: 6px;"
                                       f"color: {self.text_btn_color};")

        search_copy_button = self.create_push_button(text=self.copy_text, font=self.font_t, x=138,
                                                     y=31, command=self.m_search_copy_logic)
        search_copy_button.setStyleSheet(f"background-color: {self.bg_btn_color};"
                                         f"border: 1px solid {self.border_color};"
                                         "border-radius: 6px;"
                                         f"color: {self.text_btn_color};")

        search_watch_button = self.create_push_button(text=self.watch_text, font=self.font_t, x=138,
                                                     y=31, command=self.m_search_watch_logic)
        search_watch_button.setStyleSheet(f"background-color: {self.bg_btn_color};"
                                         f"border: 1px solid {self.border_color};"
                                         "border-radius: 6px;"
                                         f"color: {self.text_btn_color};")

        search_choice_account_layout.addWidget(search_choice_text, alignment=Qt.AlignmentFlag.AlignLeft)
        search_choice_account_layout.addWidget(self.search_account_combo_box, alignment=Qt.AlignmentFlag.AlignRight)

        search_password_layout.addWidget(search_password_text, alignment=Qt.AlignmentFlag.AlignLeft)
        search_password_layout.addWidget(self.search_password_output_line, alignment=Qt.AlignmentFlag.AlignRight)

        search_buttons_layout.addWidget(search_back_button)
        search_buttons_layout.addWidget(search_copy_button)
        search_buttons_layout.addWidget(search_watch_button)

        search_main_vertical_layout.addWidget(search_account_text, alignment=Qt.AlignmentFlag.AlignLeft)
        search_main_vertical_layout.addWidget(search_menu_text, alignment=Qt.AlignmentFlag.AlignCenter)
        search_main_vertical_layout.addLayout(search_choice_account_layout)
        search_main_vertical_layout.addLayout(search_password_layout)
        search_main_vertical_layout.addWidget(self.search_error_text, alignment=Qt.AlignmentFlag.AlignCenter)
        search_main_vertical_layout.addLayout(search_buttons_layout)

        search_widget.setLayout(search_main_vertical_layout)
        self.search_window.setCentralWidget(search_widget)

        self.search_window.show()
        self.m_window.close()

    # Search :: logic.
    def m_search_watch_logic(self):
        print("Search - Watch :: Start")
        watch_combo_text = self.search_account_combo_box.currentText().split()

        if len(watch_combo_text) == 2:
            watch_login = str(watch_combo_text[0])
            watch_source = str(watch_combo_text[1])

            with sqlite3.connect(f"{self.user_id}.db") as sql:
                cursor = sql.cursor()
                cursor.execute("""
                SELECT password 
                FROM info 
                WHERE (login == ? AND source == ?)
                ;""", (watch_login, watch_source))
                result = cursor.fetchone()

                self.search_password_output_line.setText(str(result[0]))

                self.search_error_text.setText(self.done)
                self.search_error_text.setFixedSize(465, 21)
                self.search_error_text.setStyleSheet("color: green;")
                self.search_password_output_line.setDisabled(False)
        else:
            print("Search - Watch :: Choose account!")
            self.search_error_text.setText(self.error_text_choose_account)
            self.search_error_text.setFixedSize(465, 21)
            self.search_error_text.setStyleSheet("color: red;")
            self.search_password_output_line.clear()
            self.search_password_output_line.setDisabled(True)

    # Search :: Copy.
    def m_search_copy_logic(self):
        print("Search - Copy :: Start")
        password_text_for_copy = str(self.search_password_output_line.text())

        if len(password_text_for_copy) != 0:
            copy(password_text_for_copy)
            print("Search - Copy :: Password was copied!")
            self.search_error_text.setText(self.copied_text)
            self.search_error_text.setFixedSize(465, 21)
            self.search_error_text.setStyleSheet("color: green;")
            self.search_password_output_line.setDisabled(False)
        else:
            print("Search - Copy :: Choose account!")
            self.search_error_text.setText(self.error_text_choose_account)
            self.search_error_text.setFixedSize(465, 21)
            self.search_error_text.setStyleSheet("color: red;")
            self.search_password_output_line.clear()
            self.search_password_output_line.setDisabled(True)

    # Edit Menu UI.
    def m_edit_ui(self):
        print("Edit UI :: Start")
        edit_combo_box_list = [self.nothing]

        with sqlite3.connect(f"{self.user_id}.db") as sql:
            cursor = sql.cursor()
            cursor.execute("""SELECT login, source FROM info ORDER BY source ASC;""")
            result = cursor.fetchall()
            print(result)
            if len(result) != 0:
                print("Begin to work with not empty list combo box edit menu.")
                for _account in result:
                    if str(_account[0]) not in edit_combo_box_list:
                        edit_combo_box_list.append(str(_account[0] + " " + _account[1]))
            else:
                print("Begin to work with empty combo box edit menu.")

        self.edit_window = QMainWindow()
        self.edit_window.setWindowTitle(self.Edit_Title)
        self.edit_window.setFixedSize(455, 220)
        self.edit_window.setStyleSheet(f"background-color: {self.bg_color};")

        edit_widget = QWidget(self.edit_window)

        edit_main_vertical_layout = QVBoxLayout()
        edit_main_vertical_layout.setSpacing(10)

        edit_choice_layout = QHBoxLayout()
        edit_choice_layout.setSpacing(10)

        edit_accounts_layout = QHBoxLayout()
        edit_accounts_layout.setSpacing(10)

        edit_buttons_layout = QHBoxLayout()
        edit_buttons_layout.setSpacing(10)

        edit_account_text = self.create_label(text=f"{self.account_text}: {str(self.user_login_name)}", font=self.font_p, x=435, y=21)
        edit_account_text.setStyleSheet(f"background-color: {self.bg_btn_color};"
                                       f"border: 1px solid {self.border_color};"
                                       f"color: {self.text_color};")

        edit_menu_text = self.create_label(text=self.Edit_Title, font=self.font_h, x=110, y=26)
        edit_menu_text.setStyleSheet(f"color: {self.text_color};")

        edit_choice_text = self.create_label(text=self.search_choice_account_text, font=self.font_t, x=150, y=20)
        edit_choice_text.setStyleSheet(f"color: {self.text_color};")

        self.edit_account_combo_box = self.create_combo_box(font=self.font_p, x=270, y=26, items=edit_combo_box_list)
        self.edit_account_combo_box.setStyleSheet(f"background-color: {self.bg_btn_color};"
                                            "border-radius: 4px;"
                                            f"border: 1px solid {self.border_color};"
                                            f"color: {self.text_btn_color};")

        edit_edit_text = self.create_label(text=self.edit_text, font=self.font_t, x=40, y=20)
        edit_edit_text.setStyleSheet(f"color: {self.text_color};")
        edit_edit_text.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.edit_login_input_line = self.create_line_edit(font=self.font_i, x=120, y=26)
        self.edit_login_input_line.setFont(self.font_p)
        self.edit_login_input_line.setFixedSize(120, 26)
        self.edit_login_input_line.setStyleSheet(f"background-color: {self.bg_inp_color};"
                                           "border-radius: 4px;"
                                           f"border: 1px solid {self.border_color};"
                                           f"color: {self.text_inp_color};")
        self.edit_login_input_line.setDisabled(True)

        self.edit_password_input_line = self.create_line_edit(font=self.font_i, x=120, y=26)
        self.edit_password_input_line.setFont(self.font_p)
        self.edit_password_input_line.setFixedSize(120, 26)
        self.edit_password_input_line.setStyleSheet(f"background-color: {self.bg_inp_color};"
                                           "border-radius: 4px;"
                                           f"border: 1px solid {self.border_color};"
                                           f"color: {self.text_inp_color};")
        self.edit_password_input_line.setDisabled(True)

        self.edit_source_input_line = self.create_line_edit(font=self.font_i, x=120, y=26)
        self.edit_source_input_line.setFont(self.font_p)
        self.edit_source_input_line.setFixedSize(120, 26)
        self.edit_source_input_line.setStyleSheet(f"background-color: {self.bg_inp_color};"
                                           "border-radius: 4px;"
                                           f"border: 1px solid {self.border_color};"
                                           f"color: {self.text_inp_color};")
        self.edit_source_input_line.setDisabled(True)

        self.edit_error_text = self.create_label(text=" ", font=self.font_p, x=455, y=21)
        self.edit_error_text.setAlignment(Qt.AlignmentFlag.AlignCenter)

        edit_back_button = self.create_push_button(text=self.back_text, font=self.font_t, x=101,
                                                     y=31, command=self.from_edit_to_m)
        edit_back_button.setStyleSheet(f"background-color: {self.bg_btn_color};"
                                       f"border: 1px solid {self.border_color};"
                                       "border-radius: 6px;"
                                       f"color: {self.text_btn_color};")

        edit_choose_button = self.create_push_button(text=self.choose_text, font=self.font_t, x=101,
                                                     y=31, command=self.m_edit_logic_choice_account)
        edit_choose_button.setStyleSheet(f"background-color: {self.bg_btn_color};"
                                       f"border: 1px solid {self.border_color};"
                                       "border-radius: 6px;"
                                       f"color: {self.text_btn_color};")

        edit_delete_button = self.create_push_button(text=self.delete_text, font=self.font_t, x=101,
                                                     y=31, command=self.m_edit_delete_account)
        edit_delete_button.setStyleSheet(f"background-color: {self.bg_btn_color};"
                                       f"border: 1px solid {self.border_color};"
                                       "border-radius: 6px;"
                                       f"color: {self.text_btn_color};")

        edit_save_button = self.create_push_button(text=self.save_button, font=self.font_t, x=106,
                                                     y=31, command=self.m_edit_logic_save)
        edit_save_button.setStyleSheet(f"background-color: {self.bg_btn_color};"
                                       f"border: 1px solid {self.border_color};"
                                       "border-radius: 6px;"
                                       f"color: {self.text_btn_color};")

        edit_choice_layout.addWidget(edit_choice_text, alignment=Qt.AlignmentFlag.AlignLeft)
        edit_choice_layout.addWidget(self.edit_account_combo_box, alignment=Qt.AlignmentFlag.AlignRight)

        edit_accounts_layout.addWidget(edit_edit_text, Qt.AlignmentFlag.AlignRight)
        edit_accounts_layout.addWidget(self.edit_login_input_line)
        edit_accounts_layout.addWidget(self.edit_password_input_line)
        edit_accounts_layout.addWidget(self.edit_source_input_line)

        edit_buttons_layout.addWidget(edit_back_button)
        edit_buttons_layout.addWidget(edit_choose_button)
        edit_buttons_layout.addWidget(edit_delete_button)
        edit_buttons_layout.addWidget(edit_save_button)

        edit_main_vertical_layout.addWidget(edit_account_text, alignment=Qt.AlignmentFlag.AlignLeft)
        edit_main_vertical_layout.addWidget(edit_menu_text, alignment=Qt.AlignmentFlag.AlignCenter)
        edit_main_vertical_layout.addLayout(edit_choice_layout)
        edit_main_vertical_layout.addLayout(edit_accounts_layout)
        edit_main_vertical_layout.addWidget(self.edit_error_text, alignment=Qt.AlignmentFlag.AlignCenter)
        edit_main_vertical_layout.addLayout(edit_buttons_layout)

        edit_widget.setLayout(edit_main_vertical_layout)

        self.edit_window.setCentralWidget(edit_widget)

        self.edit_window.show()
        self.m_window.close()

    # Edit :: Choice some account logic.
    def m_edit_logic_choice_account(self):
        print("Edit Logic Choice.")
        text = self.edit_account_combo_box.currentText().split()
        try:
            if len(text) == 2:
                print("Edit :: 2 arguments was given")
                login_input_line = str(text[0])
                source_input_line = str(text[1])

                with sqlite3.connect(f"{self.user_id}.db") as sql:
                    cursor = sql.cursor()
                    cursor.execute("""SELECT password FROM info WHERE (login == ? AND source == ?);""", \
                                   (login_input_line, source_input_line))
                    result_password = cursor.fetchone()
                    result_password = str(result_password[0])

                self.edit_login_input_line.setText(login_input_line)
                self.edit_login_input_line.setDisabled(False)
                self.edit_password_input_line.setText(result_password)
                self.edit_password_input_line.setDisabled(False)
                self.edit_source_input_line.setText(source_input_line)
                self.edit_source_input_line.setDisabled(False)
                self.edit_error_text.setText("")

            else:
                print("Edit :: --Nothing--!")
                self.edit_error_text.setText(self.error_text_choose_account)
                self.edit_error_text.setFixedSize(455, 21)
                self.edit_error_text.setStyleSheet("color: red;")
                self.edit_login_input_line.setDisabled(False)
                self.edit_password_input_line.setDisabled(False)
                self.edit_source_input_line.setDisabled(False)
        except:
            print("Edit :: Fatal Error!")
            print(Exception)

    # Edit :: Delete some account.
    def m_edit_delete_account(self):
        print("Edit :: Delete")
        edit_combo_box_list = [self.nothing]
        delete_text = self.edit_account_combo_box.currentText().split()
        if len(delete_text) == 2:
            login_for_delete = str(delete_text[0])
            source_for_delete = str(delete_text[1])

            try:
                print("Edit - Delete :: try open")
                if len(login_for_delete) != 0 and len(source_for_delete) != 0:
                    with sqlite3.connect(f"{self.user_id}.db") as sql:
                        cursor = sql.cursor()
                        try:
                            cursor.execute("""
                            DELETE FROM info 
                            WHERE (login == ? AND source == ?)
                            ;""", (login_for_delete, source_for_delete))
                            sql.commit()
                            print("Edit - Delete :: Account was Deleted!")
                            self.edit_login_input_line.clear()
                            self.edit_password_input_line.clear()
                            self.edit_source_input_line.clear()

                            cursor.execute("""SELECT login, source FROM info ORDER BY source ASC;""")
                            delete_result = cursor.fetchall()
                            print(delete_result)
                            if len(delete_result) != 0:
                                print("Edit - Delete :: Begin to work with not empty list combo box edit menu.")
                                for _account in delete_result:
                                    if str(_account[0]) not in edit_combo_box_list:
                                        edit_combo_box_list.append(str(_account[0] + " " + _account[1]))
                            else:
                                print("Edit - Delete :: Was deleted the last account")

                            self.edit_account_combo_box.clear()
                            self.edit_account_combo_box.addItems(edit_combo_box_list)
                            self.edit_error_text.setText(self.done)
                            self.edit_error_text.setFixedSize(455, 21)
                            self.edit_error_text.setStyleSheet("color: green;")
                            self.edit_login_input_line.setDisabled(True)
                            self.edit_password_input_line.setDisabled(True)
                            self.edit_source_input_line.setDisabled(True)
                        except:
                            print("Edit - Delete - try delete :: Error")

                else:
                    print("Edit - Delete :: Fields are Empty!")
                    self.edit_error_text.setText(self.error_text_choose_account)
                    self.edit_error_text.setFixedSize(455, 21)
                    self.edit_error_text.setStyleSheet("color: red;")
                    self.edit_login_input_line.setDisabled(True)
                    self.edit_password_input_line.setDisabled(True)
                    self.edit_source_input_line.setDisabled(True)
            except:
                print("Edit - Delete :: Fatal Error!")
        else:
            print("Edit - Delete :: Choose account!")
            self.edit_error_text.setText(self.error_text_choose_account)
            self.edit_error_text.setFixedSize(455, 21)
            self.edit_error_text.setStyleSheet("color: red;")
            self.edit_login_input_line.setDisabled(True)
            self.edit_password_input_line.setDisabled(True)
            self.edit_source_input_line.setDisabled(True)

    # Edit UI logic Save.
    def m_edit_logic_save(self):
        print("Edit - Save :: Start")
        s = " "
        edit_combo_box_list = [self.nothing]
        old = self.edit_account_combo_box.currentText().split()
        if len(old) == 2:
            login_old = str(old[0])
            source_old = str(old[1])
            login_save = str(self.edit_login_input_line.text())
            password_save = str(self.edit_password_input_line.text())
            source_save = str(self.edit_source_input_line.text())

            if s in login_save  or s in password_save or s in source_save:
                print("Edit - Save :: Do not use space!")
                self.edit_error_text.setText(self.error_text_spaces)
                self.edit_error_text.setFixedSize(455, 21)
                self.edit_error_text.setStyleSheet("color: red;")
                self.edit_error_text.setVisible(True)
            else:
                if len(login_save) != 0 and len(password_save) != 0 and len(source_save) != 0:
                    print("Edit - Save :: Begin to Save")
                    with sqlite3.connect(f"{self.user_id}.db") as sql:
                        cursor = sql.cursor()
                        cursor.execute("""
                                SELECT login, source, password, userID 
                                FROM info 
                                WHERE 
                                (login == ? AND source == ?)
                                ;""", (login_old, source_old))
                        result_save = cursor.fetchone()
                        old_account_id = str(result_save[3])

                        if str(result_save[0]) != login_save or \
                                str(result_save[1]) != source_save or \
                                str(result_save[2]) != password_save:
                            cursor.execute(""" SELECT login, source, userID FROM info;""")
                            check_on_same = cursor.fetchall()
                            check_on_same_digit = 0
                            for _account in check_on_same:
                                print(f"old - {_account[0]}\n"
                                      f"new - {login_save}\n"
                                      f"old - {_account[1]}\n"
                                      f"new - {source_save}\n----------")
                                if str(_account[0]) == str(login_save) and str(_account[1]) == str(source_save) and \
                                        str(_account[2]) != old_account_id:
                                    print("SAME!")
                                    continue
                                else:
                                    check_on_same_digit += 1

                            print(len(check_on_same))
                            print(check_on_same_digit)

                            if len(check_on_same) == check_on_same_digit or len(check_on_same) == check_on_same_digit:
                                try:
                                    print("Edit - Save :: Ready for save new information about account")
                                    cursor.execute(f"""
                                            UPDATE info 
                                            SET login = ?, password = ?, source = ? 
                                            WHERE (login = ? AND source = ?)
                                            ;""", (login_save, password_save, source_save, login_old, source_old))
                                    sql.commit()
                                    print("Edit - Save :: Information was updated!")

                                    cursor.execute("""SELECT login, source FROM info ORDER BY source ASC;""")
                                    result_after_save = cursor.fetchall()
                                    print(result_after_save)
                                    if len(result_after_save) != 0:
                                        print("Edit - Save :: Begin to work with not empty list combo box edit menu.")
                                        for _account in result_after_save:
                                            if str(_account[0]) not in edit_combo_box_list:
                                                edit_combo_box_list.append(str(_account[0] + " " + _account[1]))
                                    else:
                                        print("Edit - Save :: Was deleted the last account")
                                    print(edit_combo_box_list)

                                    self.edit_account_combo_box.clear()
                                    self.edit_account_combo_box.addItems(edit_combo_box_list)
                                    self.edit_error_text.setText(self.done)
                                    self.edit_error_text.setFixedSize(455, 21)
                                    self.edit_error_text.setStyleSheet("color: green;")
                                    self.edit_login_input_line.setDisabled(True)
                                    self.edit_password_input_line.setDisabled(True)
                                    self.edit_source_input_line.setDisabled(True)
                                    self.edit_login_input_line.clear()
                                    self.edit_password_input_line.clear()
                                    self.edit_source_input_line.clear()
                                except:
                                    print("Edit - Save :: Fatal Error on update step")
                                    print(Exception)
                            else:
                                print("Edit - Save :: was found same login and source ( final error step )")
                                self.edit_error_text.setText(self.error_text_same_accounts)
                                self.edit_error_text.setFixedSize(455, 21)
                                self.edit_error_text.setStyleSheet("color: red;")
                                self.edit_login_input_line.setDisabled(True)
                                self.edit_password_input_line.setDisabled(True)
                                self.edit_source_input_line.setDisabled(True)
                                self.edit_login_input_line.clear()
                                self.edit_password_input_line.clear()
                                self.edit_source_input_line.clear()
                        else:
                            print("All elements are Same.")
                            self.edit_error_text.setText(self.error_text_same_accounts)
                            self.edit_error_text.setFixedSize(455, 21)
                            self.edit_error_text.setStyleSheet("color: red;")
                            self.edit_login_input_line.setDisabled(True)
                            self.edit_password_input_line.setDisabled(True)
                            self.edit_source_input_line.setDisabled(True)
                            self.edit_login_input_line.clear()
                            self.edit_password_input_line.clear()
                            self.edit_source_input_line.clear()
                else:
                    print("Edit - Save :: Fields Empty!")
                    self.edit_error_text.setText(self.error_text_choose_account)
                    self.edit_error_text.setFixedSize(455, 21)
                    self.edit_error_text.setStyleSheet("color: red;")
                    self.edit_login_input_line.setDisabled(True)
                    self.edit_password_input_line.setDisabled(True)
                    self.edit_source_input_line.setDisabled(True)
                    self.edit_login_input_line.clear()
                    self.edit_password_input_line.clear()
                    self.edit_source_input_line.clear()
        else:
            print("Edit - Save :: Choose account!")
            self.edit_error_text.setText(self.error_text_choose_account)
            self.edit_error_text.setFixedSize(455, 21)
            self.edit_error_text.setStyleSheet("color: red;")
            self.edit_login_input_line.setDisabled(True)
            self.edit_password_input_line.setDisabled(True)
            self.edit_source_input_line.setDisabled(True)
            self.edit_login_input_line.clear()
            self.edit_password_input_line.clear()
            self.edit_source_input_line.clear()

    # Export logic.
    def m_export(self):
        print("Export :: Start")
        export_data = list()
        with sqlite3.connect(f"{self.user_id}.db") as sql:
            cursor = sql.cursor()
            cursor.execute("""SELECT source, login, password FROM info ORDER BY source ASC;""")
            result = cursor.fetchall()

        if len(result) == 0:
            print("List Empty!")
            with open(f"{variables.direction}\{variables.export_dir}\{self.user_login_name}-Password.txt", "w") as file:
                file.write("No Passwords!")
                file.close()
        else:
            i = 1
            for _account in result:
                export_data.append(f"{i}) Source: {_account[0]}; Login: {_account[1]}; Password: {_account[2]}.\n")
                i += 1
            with open(f"{variables.direction}\{variables.export_dir}\{self.user_login_name}-Password.txt", "w") \
                    as txt_file:
                for _item in export_data:
                    txt_file.write(_item)
                txt_file.close()

            with open(f"{variables.direction}\{self.user_id}.db", "rb") as read_db:
                readed_db = read_db.read()
                read_db.close()

            with open(f"{variables.direction}\{variables.export_dir}\{self.user_id}.db", "wb") as file_db:
                file_db.write(readed_db)
                file_db.close()
                print("Information was Exported!")

    # Help Menu UI.
    def m_help_ui(self):
        print("Help UI :: Start")
        self.help_window = QMainWindow()
        self.help_window.setWindowTitle(self.Help_Title)
        self.help_window.setFixedSize(950, 420)
        self.help_window.setStyleSheet(f"background-color: {self.bg_color}")

        help_main_text = QLabel(self.help_window)
        help_main_text.setText(self.help)
        help_main_text.setFont(self.font_t)
        help_main_text.setGeometry(20, 25, 960, 390)
        help_main_text.setStyleSheet(f"color: {self.text_color};"
                                          "padding: 0px;"
                                          "margin: 0px")

        help_theme_text = QLabel(self.help_window)
        help_theme_text.setText(self.Help_Title)
        help_theme_text.setFont(self.font_h)
        help_theme_text.setGeometry(420, 10, 100, 26)
        help_theme_text.setStyleSheet(f"color: {self.text_color}")

        help_back_button = QPushButton(self.help_window)
        help_back_button.setText(self.back_text)
        help_back_button.setFont(self.font_t)
        help_back_button.setGeometry(400, 370, 150, 35)
        help_back_button.setStyleSheet(f"background-color: {self.bg_btn_color};"
                                       f"color: {self.text_btn_color};"
                                       "border-radius: 6px;"
                                       f"border: 1px solid {self.border_color};")
        help_back_button.clicked.connect(self.from_help_to_m)

        self.help_window.show()
        self.m_window.close()

    # Profile UI.
    def m_profile_ui(self):
        print("Profile UI")
        with sqlite3.connect(variables.DataBase_Enter_Name) as sql:
            cursor = sql.cursor()
            cursor.execute(f"""
            SELECT password 
            FROM info 
            WHERE userID == '{str(self.user_id)}'
            ;""")
            password = cursor.fetchone()
            password = str(password[0])

        self.profile_window = QMainWindow()
        self.profile_window.setFixedSize(240, 240)
        self.profile_window.setWindowTitle(self.Profile_Title)
        self.profile_window.setStyleSheet(f"background-color: {self.bg_color};")

        profile_widget = QWidget(self.profile_window)

        profile_main_vertical_layout = QVBoxLayout()
        profile_main_vertical_layout.setSpacing(5)

        profile_grid_layout = QGridLayout()
        profile_grid_layout.setSpacing(5)

        profile_button_grid_layout = QGridLayout()
        profile_button_grid_layout.setSpacing(5)

        self.profile_account_text = self.create_label(text=f"{self.account_text}: {str(self.user_login_name)}", font=self.font_p, x=220, y=21)
        self.profile_account_text.setStyleSheet(f"background-color: {self.bg_btn_color};"
                                        f"border: 1px solid {self.border_color};"
                                        f"color: {self.text_color};")

        profile_main_text = self.create_label(text=self.Profile_Title, font=self.font_h, x=100, y=26)
        profile_main_text.setStyleSheet(f"color: {self.text_color}")
        profile_main_text.setAlignment(Qt.AlignmentFlag.AlignCenter)

        profile_login_text = self.create_label(text=self.e_login_text_text, font=self.font_t, x=90, y=26)
        profile_login_text.setStyleSheet(f"color: {self.text_color}")

        profile_password_text = self.create_label(text=self.e_password_text_text, font=self.font_t, x=93, y=26)
        profile_password_text.setStyleSheet(f"color: {self.text_color}")

        profile_id_text = self.create_label(text="ID:", font=self.font_t, x=20, y=26)
        profile_id_text.setStyleSheet(f"color: {self.text_color}")

        self.profile_login_input_line = self.create_line_edit(font=self.font_i, x=113, y=20)
        self.profile_login_input_line.setText(str(self.user_login_name))
        self.profile_login_input_line.setFont(self.font_i)
        self.profile_login_input_line.setFixedSize(113, 20)
        self.profile_login_input_line.setStyleSheet(f"background-color: {self.bg_inp_color};"
                                           "border-radius: 4px;"
                                           f"border: 1px solid {self.border_color};"
                                           f"color: {self.text_inp_color};")

        self.profile_password_input_line = self.create_line_edit(font=self.font_i, x=113, y=20)
        self.profile_password_input_line.setText(password)
        self.profile_password_input_line.setFont(self.font_i)
        self.profile_password_input_line.setFixedSize(113, 20)
        self.profile_password_input_line.setStyleSheet(f"background-color: {self.bg_inp_color};"
                                           "border-radius: 4px;"
                                           f"border: 1px solid {self.border_color};"
                                           f"color: {self.text_inp_color};")

        profile_id_text_value = self.create_label(text=self.user_id, font=self.font_p, x=50, y=26)
        profile_id_text_value.setStyleSheet(f"color: {self.text_color}")

        self.profile_error_text = self.create_label(text=" ", font=self.font_p, x=220, y=21)
        self.profile_error_text.setAlignment(Qt.AlignmentFlag.AlignCenter)

        profile_back_button = self.create_push_button(text=self.back_text, font=self.font_t, x=105,
                                                     y=31, command=self.from_profile_to_m)
        profile_back_button.setStyleSheet(f"background-color: {self.bg_btn_color};"
                                         f"border: 1px solid {self.border_color};"
                                         "border-radius: 6px;"
                                         f"color: {self.text_btn_color};")

        profile_save_button = self.create_push_button(text=self.save_button, font=self.font_t, x=105,
                                                     y=31, command=self.m_profile_save_logic)
        profile_save_button.setStyleSheet(f"background-color: {self.bg_btn_color};"
                                          f"border: 1px solid {self.border_color};"
                                          "border-radius: 6px;"
                                          f"color: {self.text_btn_color};")

        profile_delete_button = self.create_push_button(text=self.delete_text, font=self.font_t, x=220,
                                                     y=31, command=self.profile_delete_button_ui)
        profile_delete_button.setStyleSheet("background-color: #b00909;"
                                          "border: 1px solid #b00909;"
                                          "border-radius: 6px;"
                                          "color: #fff;")

        profile_grid_layout.addWidget(profile_login_text, 0, 0, alignment=Qt.AlignmentFlag.AlignLeft)
        profile_grid_layout.addWidget(self.profile_login_input_line, 0, 1, alignment=Qt.AlignmentFlag.AlignRight)
        profile_grid_layout.addWidget(profile_password_text, 1, 0, alignment=Qt.AlignmentFlag.AlignLeft)
        profile_grid_layout.addWidget(self.profile_password_input_line, 1, 1, alignment=Qt.AlignmentFlag.AlignRight)
        profile_grid_layout.addWidget(profile_id_text, 2, 0, alignment=Qt.AlignmentFlag.AlignLeft)
        profile_grid_layout.addWidget(profile_id_text_value, 2, 1, alignment=Qt.AlignmentFlag.AlignLeft)

        profile_button_grid_layout.addWidget(profile_back_button, 0, 0)
        profile_button_grid_layout.addWidget(profile_save_button, 0, 1)
        profile_button_grid_layout.addWidget(profile_delete_button, 1, 0, 1, 1)

        profile_main_vertical_layout.addWidget(self.profile_account_text, alignment=Qt.AlignmentFlag.AlignLeft)
        profile_main_vertical_layout.addWidget(profile_main_text, alignment=Qt.AlignmentFlag.AlignCenter)
        profile_main_vertical_layout.addLayout(profile_grid_layout)
        profile_main_vertical_layout.addWidget(self.profile_error_text, alignment=Qt.AlignmentFlag.AlignCenter)
        profile_main_vertical_layout.addLayout(profile_button_grid_layout)

        profile_widget.setLayout(profile_main_vertical_layout)

        self.profile_window.setCentralWidget(profile_widget)

        self.profile_window.show()
        self.m_window.close()

    # Profile logic.
    def m_profile_save_logic(self):
        print("Profile - Save :: Start")
        s = " "
        login_user_save = str(self.profile_login_input_line.text())
        password_user_save = str(self.profile_password_input_line.text())
        with sqlite3.connect(variables.DataBase_Enter_Name) as sql:
            cursor = sql.cursor()
            cursor.execute(f"""
            SELECT password 
            FROM info 
            WHERE userID == '{str(self.user_id)}'
            ;""")
            password = cursor.fetchone()
            password = str(password[0])

        if login_user_save == str(self.user_login_name) and password_user_save == password:
            print("Profile - Save :: No Changes. Same information")
            self.profile_error_text.setText(self.error_no_changes)
            self.profile_error_text.setFixedSize(220, 21)
            self.profile_error_text.setStyleSheet("color: orange;")
        else:
            if len(login_user_save) == 0 or len(password_user_save) == 0:
                print("Profile - Save :: The Fields are Empty!")
                self.profile_error_text.setText(self.error_text_empty)
                self.profile_error_text.setFixedSize(220, 21)
                self.profile_error_text.setStyleSheet("color: red;")
            else:
                if s in login_user_save or s in password_user_save:
                    print("Edit - Save :: Do not use space!")
                    self.profile_error_text.setText(self.error_text_spaces)
                    self.profile_error_text.setFixedSize(220, 21)
                    self.profile_error_text.setStyleSheet("color: red;")
                else:
                    print("Profile - Save :: begin to update information about user")
                    cursor.execute("""UPDATE info SET login = ?, password = ? WHERE userID == ?;""", (login_user_save, password_user_save, int(self.user_id)))
                    sql.commit()
                    print("Profile - Save :: Information was updated!")
                    self.profile_account_text.setText(f"{self.account_text}: {str(self.user_login_name)}")
                    self.user_login_name = login_user_save
                    self.profile_error_text.setText(self.done)
                    self.profile_error_text.setFixedSize(220, 21)
                    self.profile_error_text.setStyleSheet("color: green;")

    # Delete Button.
    def profile_delete_button_ui(self):
        print("Profile - Delete UI :: Start")
        self.warning_window = QMainWindow()
        self.warning_window.setWindowTitle(self.warning)
        self.warning_window.setFixedSize(300, 150)
        self.warning_window.setStyleSheet(f"background-color: {self.bg_color}")

        warning_widget = QWidget(self.warning_window)

        warning_main_vertical_layout = QVBoxLayout()
        warning_main_vertical_layout.setSpacing(0)

        warning_button_layout = QHBoxLayout()
        warning_button_layout.setSpacing(5)

        warning_text_one = self.create_label(text=self.accept_delete_one, font=self.font_p, x=300, y=21)
        warning_text_one.setStyleSheet(f"color: {self.text_color}")
        warning_text_one.setAlignment(Qt.AlignmentFlag.AlignCenter)

        warning_text_two = self.create_label(text=self.accept_delete_two, font=self.font_p, x=300, y=21)
        warning_text_two.setStyleSheet(f"color: {self.text_color}")
        warning_text_two.setAlignment(Qt.AlignmentFlag.AlignCenter)

        warning_back_button = self.create_push_button(text=self.back_text, font=self.font_t, x=100,
                                                     y=35, command=self.from_warning_to_profile)
        warning_back_button.setStyleSheet(f"color: {self.text_color};"
                                          f"background-color: {self.bg_btn_color};"
                                          f"border: 1px solid {self.border_color};"
                                          "border-radius: 6px;")

        warning_delete_button = self.create_push_button(text=self.delete_text, font=self.font_t, x=100,
                                                     y=35, command=self.profile_delete_button_logic)
        warning_delete_button.setStyleSheet("background-color: #b00909;"
                                          "border: 1px solid #b00909;"
                                          "border-radius: 6px;"
                                          "color: #fff;")

        warning_button_layout.addWidget(warning_back_button)
        warning_button_layout.addWidget(warning_delete_button)

        warning_main_vertical_layout.addWidget(warning_text_one, alignment=Qt.AlignmentFlag.AlignLeft)
        warning_main_vertical_layout.addWidget(warning_text_two, alignment=Qt.AlignmentFlag.AlignCenter)
        warning_main_vertical_layout.addLayout(warning_button_layout)

        warning_widget.setLayout(warning_main_vertical_layout)

        self.warning_window.setCentralWidget(warning_widget)

        self.warning_window.show()
        self.profile_window.close()

    # Profile Delete Logic.
    def profile_delete_button_logic(self):
        print("Profile Delete - Logic :: Start")
        with sqlite3.connect(variables.DataBase_Enter_Name) as sql:
            cursor = sql.cursor()
            cursor.execute(f""" DELETE FROM info WHERE userID == {str(self.user_id)};""")
            sql.commit()
        os.remove(f"{variables.direction}\{self.user_id}.db")
        print("Profile Delete - Logic :: User was deleted!")
        self.enter_window()
        self.warning_window.close()

    # Exit button.
    def m_exit(self):
        self.m_window.close()

# Start.
if __name__ == "__main__":
    print("Begin :: Start")
    # Create or restore Settings file.
    if not os.path.isfile(variables.settings_path):
        create_settings_file(variables.settings_path)
    else:
        print("Settings file ready!")

    # Create 'DataBase.db' file.
    if not os.path.isfile(variables.DataBase_Enter_Name):
        with sqlite3.connect(variables.DataBase_Enter_Name) as sql:
            cursor = sql.cursor()
            cursor.execute("""
                CREATE TABLE info 
                (
                userID INTEGER PRIMARY KEY AUTOINCREMENT, 
                login TEXT NOT NULL, 
                password TEXT NOT NULL
                )
                ;""")
            sql.commit()

    if not os.path.isdir(f"{variables.direction}\{variables.export_dir}"):
        os.mkdir(f"{variables.direction}\{variables.export_dir}")
        print("Dir was created")
    else:
        print("Dir Ready")
    EnterMenuGraphic()
import tkinter as tk
from tkinter import ttk
import requests
import threading
import traceback  # Для детального виведення помилок

# Список валют
CURRENCY_NAMES = {
    "USD": "Долар США",
    "AED": "Дирхам ОАЕ",
    "AFN": "Афганський афгані",
    "ALL": "Албанський лек",
    "AMD": "Вірменський драм",
    "ANG": "Нідерландський гульден",
    "AOA": "Ангольська кванза",
    "ARS": "Аргентинське песо",
    "AUD": "Австралійський долар",
    "AWG": "Арубський флорин",
    "AZN": "Азербайджанський манат",
    "BAM": "Конвертовна марка Боснії і Герцеговини",
    "BBD": "Барбадоський долар",
    "BDT": "Бангладеська така",
    "BGN": "Болгарський лев",
    "BHD": "Бахрейнський динар",
    "BIF": "Бурундійський франк",
    "BMD": "Бермудський долар",
    "BND": "Брунейський долар",
    "BOB": "Болівійський болівіано",
    "BRL": "Бразильський реал",
    "BSD": "Багамський долар",
    "BTN": "Бутанський нгултрум",
    "BWP": "Ботсванська пула",
    "BYN": "Білоруський рубль",
    "BZD": "Белізький долар",
    "CAD": "Канадський долар",
    "CDF": "Конголезький франк",
    "CHF": "Швейцарський франк",
    "CLF": "Чилійський юнідадес де фоменто",
    "CLP": "Чилійське песо",
    "CNH": "Офшорний китайський юань",
    "CNY": "Китайський юань женьміньбі",
    "COP": "Колумбійське песо",
    "CRC": "Коста-риканський колон",
    "CUP": "Кубинське песо",
    "CVE": "Ескудо Кабо-Верде",
    "CZK": "Чеська крона",
    "DJF": "Джибутійський франк",
    "DKK": "Данська крона",
    "DOP": "Домініканське песо",
    "DZD": "Алжирський динар",
    "EGP": "Єгипетський фунт",
    "ERN": "Еритрейська накфа",
    "ETB": "Ефіопський бир",
    "EUR": "Євро",
    "FJD": "Фіджійський долар",
    "FKP": "Фунт Фолклендських островів",
    "FOK": "Фарерська крона",
    "GBP": "Фунт стерлінгів",
    "GEL": "Грузинський ларі",
    "GGP": "Гернсійський фунт",
    "GHS": "Ганський седі",
    "GIP": "Гібралтарський фунт",
    "GMD": "Гамбійський даласі",
    "GNF": "Гвінейський франк",
    "GTQ": "Гватемальський кетсаль",
    "GYD": "Гаянський долар",
    "HKD": "Гонконгський долар",
    "HNL": "Гондураська лемпіра",
    "HRK": "Хорватська куна",
    "HTG": "Гаїтянський гурд",
    "HUF": "Угорський форинт",
    "IDR": "Індонезійська рупія",
    "ILS": "Ізраїльський новий шекель",
    "IMP": "Менкський фунт",
    "INR": "Індійська рупія",
    "IQD": "Іракський динар",
    "IRR": "Іранський ріал",
    "ISK": "Ісландська крона",
    "JEP": "Джерсійський фунт",
    "JMD": "Ямайський долар",
    "JOD": "Йорданський динар",
    "JPY": "Японська єна",
    "KES": "Кенійський шилінг",
    "KGS": "Киргизький сом",
    "KHR": "Камбоджійський рієль",
    "KID": "Кірибатійський долар",
    "KMF": "Коморський франк",
    "KRW": "Південнокорейська вона",
    "KWD": "Кувейтський динар",
    "KYD": "Долар Кайманових островів",
    "KZT": "Казахстанський тенге",
    "LAK": "Лаоський кіп",
    "LBP": "Ліванський фунт",
    "LKR": "Шрі-ланкійська рупія",
    "LRD": "Ліберійський долар",
    "LSL": "Лоті Лесото",
    "LYD": "Лівійський динар",
    "MAD": "Марокканський дирхам",
    "MDL": "Молдовський лей",
    "MGA": "Малагасійський аріарі",
    "MKD": "Північномакедонський денар",
    "MMK": "М'янманський к'ят",
    "MNT": "Монгольський тугрик",
    "MOP": "Аоминська патака",
    "MRU": "Мавританська угія",
    "MUR": "Маврикійська рупія",
    "MVR": "Мальдівська руфія",
    "MWK": "Малавійська квача",
    "MXN": "Мексиканське песо",
    "MYR": "Малайзійський ринггіт",
    "MZN": "Мозамбіцький метікал",
    "NAD": "Намібійський долар",
    "NGN": "Нігерійська найра",
    "NIO": "Нікарагуанська кордоба",
    "NOK": "Норвезька крона",
    "NPR": "Непальська рупія",
    "NZD": "Новозеландський долар",
    "OMR": "Оманський ріал",
    "PAB": "Панамська бальбоа",
    "PEN": "Перуанський соль",
    "PGK": "Кіна Папуа-Нової Гвінеї",
    "PHP": "Філіппінське песо",
    "PKR": "Пакистанська рупія",
    "PLN": "Польський злотий",
    "PYG": "Парагвайський гуарані",
    "QAR": "Катарський ріал",
    "RON": "Румунський лей",
    "RSD": "Сербський динар",
    "RUB": "Російський рубль",
    "RWF": "Руандійський франк",
    "SAR": "Саудівський ріал",
    "SBD": "Долар Соломонових Островів",
    "SCR": "Сейшельська рупія",
    "SDG": "Суданський фунт",
    "SEK": "Шведська крона",
    "SGD": "Сінгапурський долар",
    "SHP": "Фунт Святої Єлени",
    "SLE": "Сьєрра-леонський леоне",
    "SLL": "Сьєрра-леонський леоне",
    "SOS": "Сомалійський шилінг",
    "SRD": "Суринамський долар",
    "SSP": "Південносуданський фунт",
    "STN": "Добра Сан-Томе і Принсіпі",
    "SYP": "Сирійський фунт",
    "SZL": "Свазілендський лілангені",
    "THB": "Таїландський бат",
    "TJS": "Таджицький сомоні",
    "TMT": "Туркменський манат",
    "TND": "Туніський динар",
    "TOP": "Тонганська паанга",
    "TRY": "Турецька ліра",
    "TTD": "Долар Тринідаду і Тобаго",
    "TVD": "Тувалійський долар",
    "TWD": "Новий тайванський долар",
    "TZS": "Танзанійський шилінг",
    "UAH": "Українська гривня",
    "UGX": "Угандійський шилінг",
    "UYU": "Уругвайське песо",
    "UZS": "Узбецький сум",
    "VES": "Венесуельський болівар",
    "VND": "В'єтнамський донг",
    "VUV": "Вануатський вату",
    "WST": "Самоанська тала",
    "XAF": "Центральноафриканський франк",
    "XCD": "Східно-карибський долар",
    "XCG": "Карибский гульден",
    "XDR": "Спеціальні права запозичення",
    "XOF": "Західноафриканський франк",
    "XPF": "Французький тихоокеанський франк",
    "YER": "Єменський ріал",
    "ZAR": "Південноафриканський ранд",
    "ZMW": "Замбійська квача",
    "ZWG": "Зімбабвійський Золотий",
    "ZWL": "Зімбабвійський долар",
}


class Application(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Currency Converter")
        self.geometry("500x500")

        self.service = CurrencyService()  # Створення сервісу

        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True)

        # Ініціалізація вкладок
        self.converter_tab = ConverterTab(self.notebook, self.service)
        self.rates_tab = RatesTab(self.notebook, self.service)
        self.crypto_tab = CryptoTab(self.notebook, self.service)
        self.settings_tab = SettingsTab(
            self.notebook, self.service, self.rates_tab, self
        )

        self.notebook.add(self.converter_tab, text="Конвертер валют")
        self.notebook.add(self.rates_tab, text="Курси валют")
        self.notebook.add(self.crypto_tab, text="Курси криптовалют")
        self.notebook.add(self.settings_tab, text="Налаштування")


class ConverterTab(ttk.Frame):
    def __init__(self, parent, service):
        super().__init__(parent)
        self.service = service
        self.rates = self.service.rates
        self.create_converter_tab()

    # Створення інтерфейсу для конвертації
    def create_converter_tab(self):
        ttk.Label(
            self,
            text="Оберіть валюти та виконайте конвертацію",
            font=("Arial", 11, "bold"),
        ).pack(pady=10)

        currency_options = [
            f"{code} ({CURRENCY_NAMES.get(code, '')})" for code in self.rates.keys()
        ]

        # Випадний список 1
        self.from_currency = ttk.Combobox(self, values=currency_options, width=40)
        self.from_currency.insert(0, "Валюта")
        self.from_currency.pack(pady=5)
        self.from_currency.bind(
            "<FocusIn>",
            lambda event: (
                self.from_currency.delete(0, "end")
                if self.from_currency.get() == "Валюта"
                else None
            ),
        )
        self.from_currency.bind(
            "<FocusOut>",
            lambda event: (
                self.from_currency.insert(0, "Валюта")
                if not self.from_currency.get()
                else None
            ),
        )
        self.from_currency.bind("<Return>", lambda e: self.to_currency.focus_set())

        # Кнопка для свапу
        self.swap_button = ttk.Button(
            self, text="⇄", command=self.swap_currencies, width=3
        )
        self.swap_button.pack(padx=5)

        # Випадний список 2
        self.to_currency = ttk.Combobox(self, values=currency_options, width=40)
        self.to_currency.insert(0, "Валюта")
        self.to_currency.pack(pady=10)
        self.to_currency.bind(
            "<FocusIn>",
            lambda event: (
                self.to_currency.delete(0, "end")
                if self.to_currency.get() == "Валюта"
                else None
            ),
        )
        self.to_currency.bind(
            "<FocusOut>",
            lambda event: (
                self.to_currency.insert(0, "Валюта")
                if not self.to_currency.get()
                else None
            ),
        )
        self.to_currency.bind("<Return>", lambda e: self.amount_entry.focus_set())

        # Поле для введення суми
        self.amount_entry = ttk.Entry(self)
        self.amount_entry.pack(pady=(10, 10))
        self.amount_entry.insert(0, "Введіть суму")
        self.amount_entry.bind(
            "<FocusIn>",
            lambda event: (
                self.amount_entry.delete(0, "end")
                if self.amount_entry.get() == "Введіть суму"
                else None
            ),
        )
        self.amount_entry.bind(
            "<FocusOut>",
            lambda event: (
                self.amount_entry.insert(0, "Введіть суму")
                if not self.amount_entry.get()
                else None
            ),
        )
        self.amount_entry.bind("<Return>", lambda e: self.convert_currency())

        # Кнопка для конвертації
        convert_button = ttk.Button(
            self, text="Конвертувати", command=self.convert_currency
        )
        convert_button.pack(pady=10)

        # Поле для виведення результату
        self.result_label = ttk.Label(self, text="", style="Result.TLabel")
        self.result_label.pack(pady=10)

    # Конвертація валют
    def convert_currency(self):
        try:
            amount = float(self.amount_entry.get())
            from_currency = self.from_currency.get().upper().split(" ")[0]
            to_currency = self.to_currency.get().upper().split(" ")[0]

            if from_currency in self.rates and to_currency in self.rates:
                converted_amount = (amount / self.rates[from_currency]) * self.rates[
                    to_currency
                ]

                self.result_label.config(
                    text=f"{amount} {from_currency} = {converted_amount:.3f} {to_currency}"
                )
            else:
                self.result_label.config(text="Некоректна валюта")
        except ValueError:
            self.result_label.config(text="Введіть коректну суму")

    # Свап валют
    def swap_currencies(self):
        from_val = self.from_currency.get()
        to_val = self.to_currency.get()
        self.from_currency.set(to_val)
        self.to_currency.set(from_val)
        self.convert_currency()  # Оновлення результату після свапу


class RatesTab(ttk.Frame):
    def __init__(self, parent, service):
        super().__init__(parent)
        self.service = service
        self.rates = self.service.rates
        self.column_names = {"Валюта": "Валюта", "Курс": "Курс"}
        # Список для зберігання посилань на дерева та валюти користувацьких вкладок
        self.custom_trees = []
        self.create_rates_tab()

    def setup_search_entry(self, entry_widget, command):
        """Допоміжний метод для налаштування полів пошуку"""
        entry_widget.insert(0, "Введіть назву валюти")
        entry_widget.bind(
            "<FocusIn>",
            lambda event: (
                entry_widget.delete(0, "end")
                if entry_widget.get() == "Введіть назву валюти"
                else None
            ),
        )
        entry_widget.bind(
            "<FocusOut>",
            lambda event: (
                entry_widget.insert(0, "Введіть назву валюти")
                if not entry_widget.get()
                else None
            ),
        )
        entry_widget.bind("<KeyRelease>", lambda event: command())

    # Інтерфейс для відображення курсів валют
    def create_rates_tab(self):
        self.rates_notebook = ttk.Notebook(self)
        self.rates_notebook.pack(expand=True, fill="both")

        # Створення вкладок
        self.uah_tab = ttk.Frame(self.rates_notebook)
        self.usd_tab = ttk.Frame(self.rates_notebook)
        self.eur_tab = ttk.Frame(self.rates_notebook)

        self.rates_notebook.add(self.uah_tab, text="До UAH")
        self.rates_notebook.add(self.usd_tab, text="До USD")
        self.rates_notebook.add(self.eur_tab, text="До EUR")

        # Додати поле пошуку для кожної вкладки
        self.uah_search_entry = ttk.Entry(self.uah_tab)
        self.uah_search_entry.pack(pady=(20, 10))
        self.uah_search_entry.insert(0, "Введіть назву валюти")
        self.uah_search_entry.bind(
            "<FocusIn>",
            lambda event: (
                self.uah_search_entry.delete(0, "end")
                if self.uah_search_entry.get() == "Введіть назву валюти"
                else None
            ),
        )
        self.uah_search_entry.bind(
            "<FocusOut>",
            lambda event: (
                self.uah_search_entry.insert(0, "Введіть назву валюти")
                if not self.uah_search_entry.get()
                else None
            ),
        )
        self.uah_search_entry.bind(
            "<KeyRelease>", lambda event: self.search_currency_uah(self.uah_tree, "UAH")
        )

        self.usd_search_entry = ttk.Entry(self.usd_tab)
        self.usd_search_entry.pack(pady=(20, 10))
        self.usd_search_entry.insert(0, "Введіть назву валюти")
        self.usd_search_entry.bind(
            "<FocusIn>",
            lambda event: (
                self.usd_search_entry.delete(0, "end")
                if self.usd_search_entry.get() == "Введіть назву валюти"
                else None
            ),
        )
        self.usd_search_entry.bind(
            "<FocusOut>",
            lambda event: (
                self.usd_search_entry.insert(0, "Введіть назву валюти")
                if not self.usd_search_entry.get()
                else None
            ),
        )
        self.usd_search_entry.bind(
            "<KeyRelease>", lambda event: self.search_currency_usd(self.usd_tree, "USD")
        )

        self.eur_search_entry = ttk.Entry(self.eur_tab)
        self.eur_search_entry.pack(pady=(20, 10))
        self.eur_search_entry.insert(0, "Введіть назву валюти")
        self.eur_search_entry.bind(
            "<FocusIn>",
            lambda event: (
                self.eur_search_entry.delete(0, "end")
                if self.eur_search_entry.get() == "Введіть назву валюти"
                else None
            ),
        )
        self.eur_search_entry.bind(
            "<FocusOut>",
            lambda event: (
                self.eur_search_entry.insert(0, "Введіть назву валюти")
                if not self.eur_search_entry.get()
                else None
            ),
        )
        self.eur_search_entry.bind(
            "<KeyRelease>", lambda event: self.search_currency_eur(self.eur_tree, "EUR")
        )

        # Формування списків валют
        self.uah_tree = self.create_rates_table(self.uah_tab, "UAH")
        self.usd_tree = self.create_rates_table(self.usd_tab, "USD")
        self.eur_tree = self.create_rates_table(self.eur_tab, "EUR")

        # Кнопка для оновлення курсів
        update_button = ttk.Button(
            self, text="Оновити курси", command=self.manual_update_rates
        )
        update_button.pack(pady=(10, 5))

        # Створення полів для виведення тексту
        self.global_status_label = ttk.Label(self, text="", font=("Arial", 10))
        self.global_status_label.pack(pady=(0, 10))

    # Створення таблиці з валютами
    def create_rates_table(self, tab, base_currency):
        # Контейнер для Treeview і Scrollbar
        frame = ttk.Frame(tab)
        frame.pack(expand=True, fill="both", padx=10, pady=10)

        # Створюємо Treeview
        tree = ttk.Treeview(frame, columns=("Валюта", "Курс"), show="headings")
        tree.heading(
            "Валюта",
            text="Валюта ↕",
            command=lambda: self.sort_tree_column(
                tree,
                "Валюта",
                False,
                numeric=False,
                col_display_names=self.column_names,
            ),
        )
        tree.heading(
            "Курс",
            text="Курс ↕",
            command=lambda: self.sort_tree_column(
                tree, "Курс", False, numeric=True, col_display_names=self.column_names
            ),
        )

        # Створюємо Scrollbar
        scrollbar = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)

        # Розташування
        tree.pack(side="left", expand=True, fill="both")
        scrollbar.pack(side="right", fill="y")

        # Оновлення вмісту таблиці
        self.update_rates_table(tree, base_currency)
        return tree

    # Сортування валют
    def sort_tree_column(
        self, tree, col, reverse, numeric=False, col_display_names=None
    ):
        # Отримуємо всі рядки
        items = [(tree.set(k, col), k) for k in tree.get_children("")]

        # Визначаємо тип сортування
        if numeric:
            # Сортування курсів
            try:
                items.sort(key=lambda x: float(x[0].replace(",", "")), reverse=reverse)
            except ValueError:
                pass  # Якщо не вдається конвертувати в число
        else:
            # Сортування як текст
            items.sort(key=lambda x: x[0].lower(), reverse=reverse)

        # Переставляємо рядки у новому порядку
        for index, (val, k) in enumerate(items):
            tree.move(k, "", index)

        # Оновлюємо кольори після сортування
        for index, (_, k) in enumerate(items):
            tag = "evenrow" if index % 2 == 0 else "oddrow"
            tree.item(k, tags=(tag,))

        tree.tag_configure("evenrow", background="white")
        tree.tag_configure("oddrow", background="#f0f0f0")

        # Оновлення заголовків з напрямком
        if col_display_names:
            for cid, name in col_display_names.items():
                if cid == col:
                    arrow = " ↓" if reverse else " ↑"
                    tree.heading(cid, text=name + arrow)
                else:
                    tree.heading(cid, text=name + " ↕")

            # Повторно додаємо функцію сортування для кліку
            tree.heading(
                col,
                command=lambda: self.sort_tree_column(
                    tree, col, not reverse, numeric, col_display_names
                ),
            )

    # Пошук валют у вкладці UAH
    def search_currency_uah(self, tree, base_currency):
        self._generic_search(
            tree, self.uah_search_entry.get(), "UAH"
        )  # Отримуємо введений текст

    # Пошук валют у вкладці USD
    def search_currency_usd(self, tree, base_currency):
        self._generic_search(
            tree, self.usd_search_entry.get(), "USD"
        )  # Отримуємо введений текст

    # Пошук валют у вкладці EUR
    def search_currency_eur(self, tree, base_currency):
        self._generic_search(
            tree, self.eur_search_entry.get(), "EUR"
        )  # Отримуємо введений текст

    def _generic_search(self, tree, search_term, base_code):
        search_term = search_term.lower()
        if search_term == "введіть назву валюти":
            search_term = ""
        for row in tree.get_children():
            tree.delete(row)

        if not search_term:
            self.update_rates_table(tree, base_code)
            return

        row_counter = 0
        for currency, rate in self.rates.items():
            currency_name = CURRENCY_NAMES.get(currency, currency)
            if search_term in currency.lower() or search_term in currency_name.lower():
                converted_rate = rate / self.rates.get(base_code, 1)
                tree.insert(
                    "",
                    "end",
                    values=(f"{currency} ({currency_name})", f"{converted_rate:.4f}"),
                    tags=("even" if row_counter % 2 == 0 else "odd"),
                )
                row_counter += 1

        tree.tag_configure("even", background="#f0f0f0")
        tree.tag_configure("odd", background="#ffffff")

    # Оновлення таблиці з валютами
    def update_rates_table(self, tree, base_currency):
        # Скидаємо сортування — стрілки ↕
        tree.heading(
            "Валюта",
            text="Валюта ↕",
            command=lambda: self.sort_tree_column(
                tree,
                "Валюта",
                False,
                numeric=False,
                col_display_names=self.column_names,
            ),
        )
        tree.heading(
            "Курс",
            text="Курс ↕",
            command=lambda: self.sort_tree_column(
                tree, "Курс", False, numeric=True, col_display_names=self.column_names
            ),
        )

        for row in tree.get_children():
            tree.delete(row)

        if base_currency in self.rates:
            base_rate = self.rates[base_currency]
            for index, (currency, rate) in enumerate(self.rates.items()):
                converted_rate = rate / base_rate
                currency_name = CURRENCY_NAMES.get(currency, "")
                tag = "evenrow" if index % 2 else "oddrow"
                tree.insert(
                    "",
                    "end",
                    values=(f"{currency} ({currency_name})", f"{converted_rate:.4f}"),
                    tags=(tag,),
                )

        # Додаємо стиль до рядків
        tree.tag_configure("evenrow", background="#f0f0f0")  # Сірий фон
        tree.tag_configure("oddrow", background="white")  # Білий фон

    # Створення вкладки користувачем
    def create_custom_base_currency_tab(self, base_currency):
        # Перевіряємо, чи така вкладка вже існує
        for i in range(self.rates_notebook.index("end")):
            if self.rates_notebook.tab(i, "text") == f"До {base_currency}":
                self.rates_notebook.select(i)
                return

        new_tab = ttk.Frame(self.rates_notebook)
        self.rates_notebook.add(new_tab, text=f"До {base_currency}")
        self.rates_notebook.select(new_tab)

        # Створюємо поле пошуку
        search_entry = ttk.Entry(new_tab)
        search_entry.pack(pady=(20, 10))
        # Створюємо таблицю
        tree = self.create_rates_table(new_tab, base_currency)
        # Налаштовуємо пошук для цієї конкретної таблиці
        self.setup_search_entry(
            search_entry,
            lambda: self._generic_search(tree, search_entry.get(), base_currency),
        )
        # Зберігаємо дані про цю вкладку, щоб оновлювати її разом з усіма
        self.custom_trees.append((tree, base_currency))

    # Оновлення усіх таблиць з валютами
    def update_all_tables(self):
        self.update_rates_table(self.uah_tree, "UAH")
        self.update_rates_table(self.usd_tree, "USD")
        self.update_rates_table(self.eur_tree, "EUR")

        # Оновлення всіх створених користувачем таблиць
        for tree, base_currency in self.custom_trees:
            self.update_rates_table(tree, base_currency)

    # Оновлення курсів валют вручну
    def manual_update_rates(self):
        self.rates = self.service.get_exchange_rates()
        self.update_all_tables()
        if self.rates:
            msg = "Дані оновлено"
        else:
            msg = "Помилка оновлення даних"

        self.global_status_label.config(text=msg)


class CryptoTab(ttk.Frame):
    def __init__(self, parent, service):
        super().__init__(parent)
        self.service = service
        self.crypto_rates = self.service.crypto_rates
        self.crypto_column_names = {"Криптовалюта": "Криптовалюта", "Курс": "Курс"}
        self.create_crypto_tab()

    # Інтерфейс для криптовалют
    def create_crypto_tab(self):
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(expand=True, fill="both")

        self.crypto_tab = ttk.Frame(self.notebook)
        self.notebook.add(self.crypto_tab, text="До USDT")

        # Поле пошуку
        self.crypto_search_var = tk.StringVar()
        self.crypto_search_entry = ttk.Entry(
            self.crypto_tab, textvariable=self.crypto_search_var, width=30
        )
        self.crypto_search_entry.insert(0, "Введіть назву криптовалюти")
        self.crypto_search_entry.pack(pady=(20, 10))

        # Бінди для очищення поля при фокусі
        self.crypto_search_entry.bind(
            "<FocusIn>",
            lambda event: (
                self.crypto_search_entry.delete(0, "end")
                if self.crypto_search_entry.get() == "Введіть назву криптовалюти"
                else None
            ),
        )
        self.crypto_search_entry.bind(
            "<FocusOut>",
            lambda event: (
                self.crypto_search_entry.insert(0, "Введіть назву криптовалюти")
                if not self.crypto_search_entry.get()
                else None
            ),
        )
        self.crypto_search_entry.bind(
            "<KeyRelease>", lambda event: self.search_crypto(self.crypto_tree)
        )

        # Формування списків валют
        self.crypto_tree = self.create_crypto_table(self.crypto_tab, "USDT")

        # Кнопка для оновлення курсів криптовалют
        self.update_crypto_button = ttk.Button(
            self,
            text="Оновити курси криптовалют",
            command=self.update_crypto_data_and_table,
            width=28,
        )
        self.update_crypto_button.pack(pady=(10, 5))

        # Поле для виведення тексту
        self.crypto_status_label = ttk.Label(self, text="", font=("Arial", 10))
        self.crypto_status_label.pack(pady=(0, 10))

    # Створення таблиці з криптовалютами
    def create_crypto_table(self, tab, base_currency):
        frame = ttk.Frame(tab)
        frame.pack(expand=True, fill="both", padx=10, pady=10)

        crypto_tree = ttk.Treeview(
            frame, columns=("Криптовалюта", "Курс"), show="headings"
        )
        crypto_tree.heading(
            "Криптовалюта",
            text="Криптовалюта ↕",
            command=lambda: self.sort_crypto_column(
                crypto_tree, "Криптовалюта", False, numeric=False
            ),
        )
        crypto_tree.heading(
            "Курс",
            text="Курс ↕",
            command=lambda: self.sort_crypto_column(
                crypto_tree, "Курс", False, numeric=True
            ),
        )

        # Скролбар
        scrollbar = ttk.Scrollbar(frame, orient="vertical", command=crypto_tree.yview)
        crypto_tree.configure(yscrollcommand=scrollbar.set)
        crypto_tree.pack(side="left", expand=True, fill="both")
        scrollbar.pack(side="right", fill="y")

        # Оновлення вмісту таблиці
        self.update_crypto_table(crypto_tree)

        return crypto_tree

    # Сортування криптовалют
    def sort_crypto_column(self, crypto_tree, column, reverse, numeric=False):
        # Збираємо дані
        data = [
            (crypto_tree.set(item, column), item) for item in crypto_tree.get_children()
        ]

        # Сортуємо
        if numeric:
            data.sort(key=lambda x: float(x[0]), reverse=reverse)
        else:
            data.sort(key=lambda x: x[0].lower(), reverse=reverse)

        # Переміщаємо рядки в новому порядку
        for index, (val, item) in enumerate(data):
            crypto_tree.move(item, "", index)

        # Після сортування — оновити чергування кольорів
        for index, item in enumerate(crypto_tree.get_children()):
            tag = "evenrow" if index % 2 else "oddrow"
            crypto_tree.item(item, tags=(tag,))

        # Оновлюємо стилі тегів
        crypto_tree.tag_configure("evenrow", background="#f0f0f0")  # світло-сірий
        crypto_tree.tag_configure("oddrow", background="white")  # білий

        # Оновити заголовки: прибрати стрілки у всіх колонках
        columns = ("Криптовалюта", "Курс")
        for col in columns:
            base_name = col.split(" ")[0]
            crypto_tree.heading(
                col,
                text=base_name,
                command=lambda c=col: self.sort_crypto_column(
                    crypto_tree, c, False, numeric=(c == "Курс")
                ),
            )

        # Додаємо стрілку тільки на активну колонку
        arrow = "↓" if reverse else "↑"
        base_name = column.split(" ")[0]
        crypto_tree.heading(
            column,
            text=f"{base_name} {arrow}",
            command=lambda: self.sort_crypto_column(
                crypto_tree, column, not reverse, numeric=numeric
            ),
        )

    # Пошук криптовалют
    def search_crypto(self, crypto_tree):
        query = self.crypto_search_entry.get().lower()

        # Очищаємо дерево перед оновленням
        for row in crypto_tree.get_children():
            crypto_tree.delete(row)

        # Якщо поле пошуку порожнє, відновлюємо весь список валют
        if not query:
            self.update_crypto_table(crypto_tree)
        else:
            # Фільтруємо валюту, де її назва або код містить введений текст
            row_counter = 0  # Лічильник для визначення парності рядка
            for crypto_name, crypto_price in self.crypto_rates:
                if query in crypto_name.lower():

                    # Додаємо рядок в дерево з відповідним фоном
                    crypto_tree.insert(
                        "",
                        "end",
                        values=(crypto_name, f"{crypto_price:.4f}"),
                        tags=("even" if row_counter % 2 == 0 else "odd"),
                    )
                    row_counter += 1

        # Додамо стилі для парних та непарних рядків
        crypto_tree.tag_configure("even", background="#f0f0f0")
        crypto_tree.tag_configure("odd", background="#ffffff")

    # Оновлення таблиці з криптовалютами
    def update_crypto_table(self, crypto_tree):
        # Скидаємо сортування — стрілки ↕
        crypto_tree.heading(
            "Криптовалюта",
            text="Криптовалюта ↕",
            command=lambda: self.sort_crypto_column(
                crypto_tree, "Криптовалюта", False, numeric=False
            ),
        )
        crypto_tree.heading(
            "Курс",
            text="Курс ↕",
            command=lambda: self.sort_crypto_column(
                crypto_tree, "Курс", False, numeric=True
            ),
        )

        # Очищаємо старі дані
        for row in crypto_tree.get_children():
            crypto_tree.delete(row)

        # Оновлюємо таблицю з новими криптовалютами
        for index, (crypto_name, crypto_price) in enumerate(self.crypto_rates):
            # Чергування кольорів: парні індекси - сірий, непарні - білий
            tag = "evenrow" if index % 2 else "oddrow"
            crypto_tree.insert(
                "", "end", values=(crypto_name, f"{crypto_price:.4f}"), tags=(tag,)
            )

        # Додаємо стиль до рядків
        crypto_tree.tag_configure("evenrow", background="#f0f0f0")  # Сірий фон
        crypto_tree.tag_configure("oddrow", background="white")  # Білий фон

    # Оновлення курсів криптовалют
    def update_crypto_data_and_table(self):
        self.crypto_status_label.config(text="Оновлення даних...")
        threading.Thread(target=self.fetch_and_update_crypto).start()

    # Отримуємо оновлені курси криптовалют
    def fetch_and_update_crypto(self):
        # Отримуємо дані криптовалют в окремому потоці та оновлює таблицю в головному потоці.
        try:
            new_crypto_data = self.service.get_crypto_data()
            if new_crypto_data:
                self.crypto_rates = new_crypto_data
                self.after(0, self.update_crypto_table, self.crypto_tree)
                self.after(
                    0, self.crypto_status_label.config, {"text": "Дані оновлено"}
                )
            else:
                self.after(
                    0,
                    self.crypto_status_label.config,
                    {"text": "Помилка оновлення даних"},
                )
        except Exception as e:
            self.after(0, self.crypto_status_label.config, {"text": f"Помилка: {e}"})
            traceback.print_exc()


class SettingsTab(ttk.Frame):
    def __init__(self, parent, service, rates_tab, master_app_instance):
        super().__init__(parent)
        self.service = service
        self.rates_tab = rates_tab  # зберігаємо посилання на інший клас
        self.master_app = master_app_instance

        # Доступні шрифти
        self.available_fonts = [
            "Arial",
            "Calibri",
            "Times New Roman",
            "Verdana",
            "Segoe UI",
        ]
        self.font_sizes = [10, 11, 12, 14, 16, 18, 20]
        self.current_font = tk.StringVar(value="Arial")
        self.current_font_size = tk.IntVar(value=11)

        self.custom_tabs = {}  # Зберігатиме нові вкладки
        self.base_currency_var = tk.StringVar()

        self.create_settings_tab()

    # Інтерфейс для налаштувань
    def create_settings_tab(self):
        # -- Інтерфейс --
        ttk.Label(
            self, text="Виберіть базову валюту:", font=("Arial", 11, "bold")
        ).pack(pady=5)

        currency_options = list(CURRENCY_NAMES.keys())
        self.base_currency_selector = ttk.Combobox(
            self,
            values=currency_options,
            textvariable=self.base_currency_var,
            state="normal",
        )
        self.base_currency_selector.pack(pady=5)

        ttk.Button(
            self, text="Додати валюту", command=self.handle_base_currency_selection
        ).pack(pady=5)

        self.base_currency_message = tk.StringVar(value="")
        ttk.Label(self, textvariable=self.base_currency_message).pack(pady=(0, 10))

        ttk.Separator(self, orient="horizontal").pack(fill="x", padx=10, pady=5)

        self.auto_update_var = tk.BooleanVar(value=False)
        self.update_interval_var = tk.IntVar(value=5)

        # Стиль для чекбокса
        style = ttk.Style()
        style.configure("Bold.TCheckbutton", font=("Arial", 11, "bold"))

        self.auto_update_check = ttk.Checkbutton(
            self,
            text="Автоматичне оновлення курсів",
            variable=self.auto_update_var,
            command=self.toggle_auto_update,
            style="Bold.TCheckbutton",
        )
        self.auto_update_check.pack(pady=(5, 5))

        ttk.Label(self, text="Інтервал оновлення (хвилини):").pack(pady=5)
        self.interval_combobox = ttk.Combobox(
            self,
            values=[1, 5, 10, 15, 30, 60],
            textvariable=self.update_interval_var,
            state="readonly",
        )
        self.interval_combobox.pack(pady=(0, 10))

        ttk.Separator(self, orient="horizontal").pack(fill="x", padx=10, pady=10)

        # Шрифти
        ttk.Label(self, text="Виберіть шрифт:", font=("Arial", 11, "bold")).pack(
            pady=(5, 5)
        )
        font_selector = ttk.Combobox(
            self,
            values=self.available_fonts,
            textvariable=self.current_font,
            state="readonly",
        )
        font_selector.pack(pady=5)
        font_selector.bind(
            "<<ComboboxSelected>>",
            lambda e: self.update_all_fonts(
                self.current_font.get(), self.current_font_size.get()
            ),
        )

        ttk.Separator(self, orient="horizontal").pack(fill="x", padx=10, pady=10)

        ttk.Label(self, text="Розмір шрифту:", font=("Arial", 11, "bold")).pack(
            pady=(5, 5)
        )
        size_selector = ttk.Combobox(
            self,
            values=self.font_sizes,
            textvariable=self.current_font_size,
            state="readonly",
        )
        size_selector.pack(pady=5)
        size_selector.bind(
            "<<ComboboxSelected>>",
            lambda e: self.update_all_fonts(
                self.current_font.get(), self.current_font_size.get()
            ),
        )

    # Вибір валюти у комбобоксі
    def handle_base_currency_selection(self):
        selected_currency = (
            self.base_currency_var.get()
        )  # Отримуємо вибрану валюту з комбобокса
        if selected_currency:  # Якщо валюта вибрана
            self.rates_tab.create_custom_base_currency_tab(
                selected_currency
            )  # Створюємо вкладку для цієї валюти
            self.base_currency_message.set(
                "Перейдіть на іншу вкладку 'Курси валют'"
            )  # Оновлюємо повідомлення
        else:
            self.base_currency_message.set(
                "Будь ласка, виберіть валюту"
            )  # Повідомлення якщо валюта не вибрана

    # Оновлення шрифтів
    def update_all_fonts(self, font_family, font_size):
        new_font = (font_family, font_size)
        bold_font = (font_family, font_size, "bold")
        # Додаємо налаштування для Listbox з високим пріоритетом
        self.master_app.option_add("*TCombobox*Listbox.font", new_font, 100)
        self.master_app.option_add("*Listbox.font", new_font, 100)

        style = ttk.Style()

        # Оновлюємо базові стилі для всіх віджетів
        style.configure(".", font=new_font)
        style.configure("TButton", font=new_font)
        style.configure("TLabel", font=new_font)
        style.configure("TEntry", font=new_font)
        style.configure("TNotebook.Tab", font=new_font)

        style.configure("Treeview", font=new_font, rowheight=int(font_size * 2.5))
        style.configure("Treeview.Heading", font=bold_font)

        # Оновлення спеціальних стилів
        style.configure("Bold.TCheckbutton", font=bold_font)
        style.configure("Result.TLabel", font=bold_font)

        # Оновлення випадаючих списків
        self.master_app.option_add("*TCombobox*Listbox.font", new_font)

        # Рекурсивне оновлення для конкретних віджетів
        def apply_font(widget):
            try:
                widget_class = widget.winfo_class()

                # Combobox
                if widget_class == "TCombobox":
                    widget.configure(font=new_font)

                    try:
                        # Отримуємо доступ до внутрішнього вікна випадаючого списку
                        popdown = widget.tk.call("ttk::combobox::PopdownWindow", widget)
                        listbox = popdown + ".f.l"
                        # Примусово встановлюємо шрифт для цього Listbox
                        widget.tk.call(listbox, "configure", "-font", new_font)
                    except tk.TclError:
                        pass

                # Текстові поля
                elif widget_class == "TEntry":
                    widget.configure(font=new_font)

                # Текстові написи
                elif widget_class == "TLabel":
                    if widget.cget("style") != "Result.TLabel":
                        current_text = str(widget.cget("text"))
                        # Зберігаємо жирний шрифт для заголовків
                        if any(
                            x in current_text for x in ["Оберіть", "Виберіть", "Розмір"]
                        ):
                            widget.configure(font=bold_font)
                        else:
                            widget.configure(font=new_font)

                # Інші віджети
                else:
                    widget.configure(font=new_font)

            except tk.TclError:
                pass

            # Рекурсія для вкладених елементів
            for child in widget.winfo_children():
                apply_font(child)

        apply_font(self.master_app)
        # Оновлюємо геометрію, щоб змусити інтерфейс перерахувати розміри
        self.master_app.geometry("")

    # Автоматичне оновлення курсів валют
    def toggle_auto_update(self):
        if self.auto_update_var.get():
            self.schedule_auto_update()
        else:
            if hasattr(self, "auto_update_job"):
                self.after_cancel(self.auto_update_job)
                self.auto_update_job = None

    # Період оновлення курсів валют
    def schedule_auto_update(self):
        self.rates_tab.update_all_tables()  # Оновити всі таблиці
        interval_minutes = self.update_interval_var.get()
        interval_ms = interval_minutes * 60 * 1000
        self.auto_update_job = self.after(interval_ms, self.schedule_auto_update)


class CurrencyService:
    def __init__(self):
        self.rates = self.get_exchange_rates()
        self.crypto_rates = self.get_crypto_data()

    # Отримання курсів валют
    def get_exchange_rates(self):
        # API для валют
        api_url = "https://api.exchangerate-api.com/v4/latest/USD"
        try:
            response = requests.get(api_url)
            data = response.json()
            return data.get("rates", {})
        except Exception as e:
            print("Помилка отримання курсів валют:", e)
            return {}

    # Отримання курсів криптовалют за допомогою API
    def get_crypto_data(self):
        url = "https://pro-api.coinmarketcap.com/v1/cryptocurrency/listings/latest"
        self.coinmarketcap_api_key = "6022fc33-3844-48df-8e13-4c9ebbee295f"
        headers = {
            "Accepts": "application/json",
            "X-CMC_PRO_API_KEY": self.coinmarketcap_api_key,  # API ключ
        }
        params = {
            "start": "1",
            "limit": "100",  # Кількість криптовалют
            "convert": "USD",
        }

        try:
            response = requests.get(url, headers=headers, params=params)
            response.raise_for_status()
            data = response.json()["data"]

            # Повертаємо список (назва, ціна)
            return [(item["symbol"], item["quote"]["USD"]["price"]) for item in data]
        except Exception as e:
            print(f"Помилка отримання даних про криптовалюти: {e}")
            return []


if __name__ == "__main__":
    app = Application()
    app.mainloop()

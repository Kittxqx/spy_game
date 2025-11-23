import tkinter as tk
from tkinter import messagebox
import random

class SpyGame:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Шпион")
        self.window.attributes('-fullscreen', True)
        self.window.bind('<Escape>', lambda e: self.window.attributes('-fullscreen', False))
        self.window.configure(bg='#2C3E50')
        
        # Списки слов и игроков
        self.words = [
            "РЕСТОРАН", "БИБЛИОТЕКА", "ПЛЯЖ", "БОЛЬНИЦА",
            "ШКОЛА", "МАГАЗИН", "АЭРОПОРТ", "КИНОТЕАТР",
            "ПАРК", "МУЗЕЙ", "БАНК", "СПОРТЗАЛ",
            "Солнце", "Стол", "Часы", "Книга", "Окно", "Дождь", "Река", "Гора", "Друг", "Счастье", "Музыка", "Картина", "Кофе", "Телефон", "Цветок", "Тучка", "Воздух", "Огонь", "Вода", "Земля", "Мечта", "Путешествие", "Самолет", "Поезд", "Автомобиль", "Велосипед", "Лодка", "Ключ", "Дверь", "Одежда", "Обувь", "Еда", "Фрукт", "Овощ", "Животное", "Птица", "Рыба", "Насекомое", "Дерево", "Лист", "Камень", "Песок", "Стекло", "Металл", "Бумага", "Звук", "Цвет", "Форма", "Размер", "Запах", "Вкус", "Мысль", "Идея", "Вопрос", "Ответ", "Проблема", "Решение", "Работа", "Отдых", "Игра", "Спорт", "Танец", "Пение", "Смех", "Улыбка", "Слеза", "Волнение", "Спокойствие", "Скорость", "Тишина", "Темнота", "Свет", "Тень", "Утро", "Вечер", "Ночь", "Зима", "Лето", "Весна", "Осень", "Понедельник", "Пятница", "Праздник", "Деньги", "Подарок", "Сюрприз", "Встреча", "Прощание", "Письмо", "Рассказ", "Стихотворение", "Загадка", "Секрет", "Победа", "Поражение", "Надежда", "Память", "Будущее", "Прошлое", "Настоящее",
            "Радуга", "Компьютер", "Подушка", "Зеркало", "Тропинка", "Молоток", "Ветер", "Снег", "Лед", "Пар", "Остров", "Мост", "Завод", "Поле", "Лес", "Звезда", "Луна", "Космос", "Тень", "Свеча", "Фонарь", "Веревка", "Ножницы", "Игла", "Нитка", "Краска", "Кисть", "Мольберт", "Фотография", "Фильм", "Роль", "Сцена", "Зал", "Улица", "Площадь", "Переулок", "Фонтан", "Сады", "Ограда", "Крыша", "Подъезд", "Лифт", "Лестница", "Этаж", "Комната", "Кухня", "Спальня", "Ванная", "Балкон", "Гараж", "Подвал", "Чердак", "Сад", "Огород", "Теплица", "Инструмент", "Прибор", "Устройство", "Механизм", "Двигатель", "Колесо", "Руль", "Окно", "Двор", "Забор", "Калитка", "Ворота", "Ковер", "Шкаф", "Диван", "Кресло", "Стул", "Тарелка", "Чашка", "Ложка", "Вилка", "Нож", "Кастрюля", "Сковорода", "Холодильник", "Плита", "Духовка", "Микроволновка", "Телевизор", "Пульт", "Колонка", "Наушники", "Зарядка", "Батарея", "Аккумулятор", "Розетка", "Вилка", "Провод", "Лампа", "Абажур", "Выключатель", "Кнопка", "Рычаг", "Экран", "Клавиатура", "Мышь", "Коврик", "Сумка", "Рюкзак", "Кошелек"
        ]
        self.players = ["Влад", "Ваня", "Маша", "Злата"]
        
        self.current_player_index = 0
        self.spy_index = None
        self.current_word = None
        self.game_started = False
        
        self.create_widgets()
    
    def create_widgets(self):
        # Заголовок
        title_label = tk.Label(
            self.window, 
            text="Шпион by Kittxqx", 
            font=("Arial", 18, "bold"),
            fg="white",
            bg='#2C3E50'
        )
        title_label.pack(pady=20)
        
        # Кнопка начала игры
        self.start_button = tk.Button(
            self.window,
            text="начать",
            font=("Arial", 14, "bold"),
            bg="#27AE60",
            fg="white",
            width=20,
            height=2,
            command=self.start_game
        )
        self.start_button.pack(pady=20)
        
        # Информационная рамка
        self.info_frame = tk.Frame(self.window, bg='#2C3E50')
        self.info_frame.pack(pady=20)
        
        # Метка игрока
        self.player_label = tk.Label(
            self.info_frame,
            text="",
            font=("Arial", 12, "bold"),
            fg="#F39C12",
            bg='#2C3E50'
        )
        self.player_label.pack()
        
        # Метка слова
        self.word_label = tk.Label(
            self.info_frame,
            text="",
            font=("Arial", 18, "bold"),
            fg="#E74C3C",
            bg='#2C3E50'
        )
        self.word_label.pack(pady=10)
        
        # Кнопка показа информации для текущего игрока
        self.show_button = tk.Button(
            self.window,
            text="показать мою роль",
            font=("Arial", 12, "bold"),
            bg="#E67E22",
            fg="white",
            width=18,
            command=self.show_player_info,
            state=tk.DISABLED
        )
        self.show_button.pack(pady=5)
        
        # Кнопка передачи хода следующему игроку
        self.pass_button = tk.Button(
            self.window,
            text="передать следующему",
            font=("Arial", 12, "bold"),
            bg="#2980B9",
            fg="white",
            width=18,
            command=self.pass_to_next,
            state=tk.DISABLED
        )
        self.pass_button.pack(pady=5)
        
        # Кнопка завершения раунда
        self.end_button = tk.Button(
            self.window,
            text="Посмотреть кто Шион",
            font=("Arial", 12, "bold"),
            bg="#C0392B",
            fg="white",
            width=18,
            command=self.end_round,
            state=tk.DISABLED
        )
        self.end_button.pack(pady=5)
        
        # Статусная метка
        self.status_label = tk.Label(
            self.window,
            text="Шпион by Kittxqx",
            font=("Arial", 10),
            fg="#BDC3C7",
            bg='#2C3E50'
        )
        self.status_label.pack(pady=10)
    
    def start_game(self):
        """Начинает новую игру"""
        self.current_word = random.choice(self.words)
        self.spy_index = random.randint(0, 3)
        self.current_player_index = 0
        self.game_started = True
        
        # Обновление интерфейса
        self.start_button.config(state=tk.DISABLED)
        self.show_button.config(state=tk.NORMAL)
        self.status_label.config(text="нажать показать мою роль")
        
        # Сброс отображения
        self.player_label.config(text="")
        self.word_label.config(text="")
    
    def show_player_info(self):
        """Показывает информацию для текущего игрока"""
        if not self.game_started:
            return
            
        current_player = self.players[self.current_player_index]
        self.player_label.config(text=f"Сейчас смотрит: {current_player}")
        
        # Показываем роль и слово (или что игрок - шпион)
        if self.current_player_index == self.spy_index:
            self.word_label.config(text="🔍 ТЫ ШПИОН!\n(0_0)")
        else:
            self.word_label.config(text=f"📍 Слово:\n{self.current_word}")
        
        # Обновление состояния кнопок
        self.show_button.config(state=tk.DISABLED)
        self.pass_button.config(state=tk.NORMAL)
        self.end_button.config(state=tk.NORMAL)
        self.status_label.config(text="передать следующему")
    
    def pass_to_next(self):
        """Передает ход следующему игроку"""
        if not self.game_started:
            return
        
        # Скрываем информацию перед передачей
        self.word_label.config(text="")
        self.player_label.config(text="")
        
        # Переходим к следующему игроку
        self.current_player_index += 1
        
        if self.current_player_index < len(self.players):
            # Обновление состояния кнопок для следующего игрока
            self.show_button.config(state=tk.NORMAL)
            self.pass_button.config(state=tk.DISABLED)
            self.status_label.config(text=f"Передано игроку: {self.players[self.current_player_index]}")
        else:
            # Все игроки посмотрели свои роли
            self.status_label.config(text="заВершить чтоб посмотреть кто ")
            self.show_button.config(state=tk.DISABLED)
            self.pass_button.config(state=tk.DISABLED)
    
    def end_round(self):
        
        if not self.game_started:
            return
        
        self.game_started = False
        
        # Показываем результаты
        spy_player = self.players[self.spy_index]
        result_text = f"Конец раунда!\n\nСлово: {self.current_word}\nШпионом был: {spy_player}"
        
        messagebox.showinfo("Конец", result_text)
        
        # Сброс игры
        self.reset_game()
    
    def reset_game(self):
        """Сбрасывает игру к начальному состоянию"""
        self.player_label.config(text="")
        self.word_label.config(text="")
        self.start_button.config(state=tk.NORMAL)
        self.show_button.config(state=tk.DISABLED)
        self.pass_button.config(state=tk.DISABLED)
        self.end_button.config(state=tk.DISABLED)
        self.status_label.config(text="ИГРАТЬ ОПЯТЬ")
        
        self.current_player_index = 0
        self.spy_index = None
        self.current_word = None
        self.game_started = False
    
    def run(self):
        """Запускает приложение"""
        self.window.mainloop()


if __name__ == "__main__":
    game = SpyGame()
    game.run()
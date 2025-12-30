import tkinter as tk
from tkinter import ttk, messagebox


class CountdownTimerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Таймер обратного отсчета")
        self.root.geometry("400x300")
        self.root.resizable(False, False)

        # Переменные
        self.time_left = 0
        self.total_seconds = 0
        self.is_running = False
        self.is_paused = False
        self.update_id = None  # ID для отмены запланированного обновления

        # Создание виджетов
        self.create_widgets()

        # Обновление времени каждую секунду
        self.update_timer()

    def create_widgets(self):
        # Заголовок
        title_label = ttk.Label(self.root, text="Таймер обратного отсчета", font=("Arial", 18, "bold"))
        title_label.pack(pady=10)

        # Ввод времени
        time_frame = ttk.Frame(self.root)
        time_frame.pack(pady=20)

        ttk.Label(time_frame, text="Часы:").grid(row=0, column=0, padx=5)
        self.hours_entry = ttk.Entry(time_frame, width=5, font=("Arial", 12))
        self.hours_entry.grid(row=0, column=1, padx=5)
        self.hours_entry.insert(0, "0")

        ttk.Label(time_frame, text="Минуты:").grid(row=0, column=2, padx=5)
        self.minutes_entry = ttk.Entry(time_frame, width=5, font=("Arial", 12))
        self.minutes_entry.grid(row=0, column=3, padx=5)
        self.minutes_entry.insert(0, "1")

        ttk.Label(time_frame, text="Секунды:").grid(row=0, column=4, padx=5)
        self.seconds_entry = ttk.Entry(time_frame, width=5, font=("Arial", 12))
        self.seconds_entry.grid(row=0, column=5, padx=5)
        self.seconds_entry.insert(0, "0")

        # Отображение времени
        self.time_display = tk.Label(self.root, text="00:00:00", font=("Arial", 40, "bold"), fg="blue")
        self.time_display.pack(pady=20)

        # Кнопки управления
        button_frame = ttk.Frame(self.root)
        button_frame.pack(pady=20)

        self.start_button = ttk.Button(button_frame, text="Старт", command=self.start_timer)
        self.start_button.grid(row=0, column=0, padx=10)

        self.pause_button = ttk.Button(button_frame, text="Пауза", command=self.pause_timer, state=tk.DISABLED)
        self.pause_button.grid(row=0, column=1, padx=10)

        self.reset_button = ttk.Button(button_frame, text="Сброс", command=self.reset_timer)
        self.reset_button.grid(row=0, column=2, padx=10)

    def start_timer(self):
        try:
            hours = int(self.hours_entry.get())
            minutes = int(self.minutes_entry.get())
            seconds = int(self.seconds_entry.get())

            if hours < 0 or minutes < 0 or seconds < 0:
                messagebox.showerror("Ошибка", "Время не может быть отрицательным!")
                return

            if minutes > 59 or seconds > 59:
                messagebox.showerror("Ошибка", "Минуты и секунды должны быть меньше 60!")
                return

            self.total_seconds = hours * 3600 + minutes * 60 + seconds

            if self.total_seconds == 0:
                messagebox.showwarning("Внимание", "Установите время больше 0 секунд!")
                return

            self.time_left = self.total_seconds
            self.is_running = True
            self.is_paused = False

            # Обновление состояния кнопок
            self.start_button.config(state=tk.DISABLED)
            self.pause_button.config(state=tk.NORMAL)

            # Блокировка полей ввода
            self.hours_entry.config(state=tk.DISABLED)
            self.minutes_entry.config(state=tk.DISABLED)
            self.seconds_entry.config(state=tk.DISABLED)

            # Обновление отображения
            self.update_display()

        except ValueError:
            messagebox.showerror("Ошибка", "Пожалуйста, введите корректные числовые значения!")

    def pause_timer(self):
        if self.is_running:
            if self.is_paused:
                # Продолжить
                self.is_paused = False
                self.pause_button.config(text="Пауза")
            else:
                # Поставить на паузу
                self.is_paused = True
                self.pause_button.config(text="Продолжить")

    def reset_timer(self):
        # Отмена запланированного обновления, если оно есть
        if self.update_id:
            self.root.after_cancel(self.update_id)
            self.update_id = None

        self.is_running = False
        self.is_paused = False
        self.time_left = 0

        # Сброс отображения
        self.time_display.config(text="00:00:00", fg="blue")

        # Включение кнопки старт и полей ввода
        self.start_button.config(state=tk.NORMAL)
        self.pause_button.config(state=tk.DISABLED, text="Пауза")

        # Разблокировка полей ввода
        self.hours_entry.config(state=tk.NORMAL)
        self.minutes_entry.config(state=tk.NORMAL)
        self.seconds_entry.config(state=tk.NORMAL)

    def update_timer(self):
        if self.is_running and not self.is_paused and self.time_left > 0:
            self.time_left -= 1
            self.update_display()

            # Проверка завершения таймера
            if self.time_left == 0:
                self.timer_complete()
                return

        # Планирование следующего обновления
        self.update_id = self.root.after(1000, self.update_timer)

    def update_display(self):
        """Обновление отображения времени"""
        # Форматирование времени
        hours = self.time_left // 3600
        minutes = (self.time_left % 3600) // 60
        seconds = self.time_left % 60

        time_str = f"{hours:02d}:{minutes:02d}:{seconds:02d}"
        self.time_display.config(text=time_str)

        # Изменение цвета при малом остатке времени
        if self.time_left <= 10:
            self.time_display.config(fg="red")
        elif self.time_left <= 30:
            self.time_display.config(fg="orange")
        else:
            self.time_display.config(fg="blue")

    def timer_complete(self):
        self.is_running = False
        self.time_display.config(text="00:00:00", fg="green")

        # Включение кнопки старт
        self.start_button.config(state=tk.NORMAL)
        self.pause_button.config(state=tk.DISABLED, text="Пауза")

        # Разблокировка полей ввода
        self.hours_entry.config(state=tk.NORMAL)
        self.minutes_entry.config(state=tk.NORMAL)
        self.seconds_entry.config(state=tk.NORMAL)

        # Уведомление о завершении
        self.root.bell()  # Звуковой сигнал
        messagebox.showinfo("Таймер", "Время вышло!")


def main():
    root = tk.Tk()
    app = CountdownTimerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()

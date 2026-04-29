import tkinter as tk
import time
import math

class AnimatedClock:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Python Animated Clock")
        self.root.geometry("450x550")
        self.root.configure(bg='#0f0f1a')
        self.root.resizable(False, False)
        
        # Заголовок
        title = tk.Label(self.root, text="DOCKER CLOCK", 
                        font=('Arial', 16, 'bold'),
                        bg='#0f0f1a', fg='#00ffcc')
        title.pack(pady=10)
        
        # Цифровые часы
        self.digital_time = tk.Label(self.root, font=('DS-Digital', 40, 'bold'),
                                     bg='#0f0f1a', fg='#00ffcc')
        self.digital_time.pack(pady=10)
        
        # Дата
        self.date_label = tk.Label(self.root, font=('Arial', 12),
                                   bg='#0f0f1a', fg='#888')
        self.date_label.pack()
        
        # Canvas для аналоговых часов
        self.canvas = tk.Canvas(self.root, width=350, height=350,
                                bg='#0f0f1a', highlightthickness=0)
        self.canvas.pack(pady=20)
        
        # Рисуем циферблат
        self.center_x = 175
        self.center_y = 175
        self.radius = 150
        
        # Внешний круг
        self.canvas.create_oval(self.center_x - self.radius,
                               self.center_y - self.radius,
                               self.center_x + self.radius,
                               self.center_y + self.radius,
                               outline='#00ffcc', width=3)
        
        # Внутренний круг
        self.canvas.create_oval(self.center_x - 5, self.center_y - 5,
                               self.center_x + 5, self.center_y + 5,
                               fill='#00ffcc')
        
        # Рисуем деления и цифры
        for i in range(12):
            angle = math.radians(i * 30 - 90)
            
            # Деления
            x1 = self.center_x + (self.radius - 15) * math.cos(angle)
            y1 = self.center_y + (self.radius - 15) * math.sin(angle)
            x2 = self.center_x + (self.radius - 5) * math.cos(angle)
            y2 = self.center_y + (self.radius - 5) * math.sin(angle)
            self.canvas.create_line(x1, y1, x2, y2, fill='#00ffcc', width=2)
            
            # Цифры
            num_x = self.center_x + (self.radius - 35) * math.cos(angle)
            num_y = self.center_y + (self.radius - 35) * math.sin(angle)
            self.canvas.create_text(num_x, num_y, text=str(i+1),
                                   fill='#00ffcc', font=('Arial', 14, 'bold'))
        
        # Стрелки
        self.hour_hand = self.canvas.create_line(0, 0, 0, 0, 
                                                 fill='#ff6b6b', width=6, capstyle=tk.ROUND)
        self.minute_hand = self.canvas.create_line(0, 0, 0, 0, 
                                                   fill='#4ecdc4', width=4, capstyle=tk.ROUND)
        self.second_hand = self.canvas.create_line(0, 0, 0, 0, 
                                                   fill='#ffe66d', width=2, capstyle=tk.ROUND)
        
        # Информация о контейнере
        info = tk.Label(self.root, text="🐳 Running in Docker Container", 
                       font=('Arial', 9), bg='#0f0f1a', fg='#555')
        info.pack(pady=5)
        
        # Запускаем обновление
        self.update_clock()
        self.root.mainloop()
    
    def update_clock(self):
        # Цифровое время
        current_time = time.strftime("%H:%M:%S")
        current_date = time.strftime("%d %B %Y")
        self.digital_time.config(text=current_time)
        self.date_label.config(text=current_date)
        
        # Аналоговые стрелки
        now = time.localtime()
        hours = now.tm_hour % 12
        minutes = now.tm_min
        seconds = now.tm_sec
        
        # Углы (минус 90 градусов для 12 часов вверху)
        hour_angle = math.radians((hours * 30 + minutes * 0.5) - 90)
        minute_angle = math.radians((minutes * 6 + seconds * 0.1) - 90)
        second_angle = math.radians((seconds * 6) - 90)
        
        # Длины стрелок
        hour_len = self.radius - 55
        minute_len = self.radius - 35
        second_len = self.radius - 20
        
        # Часовая стрелка
        hour_x = self.center_x + hour_len * math.cos(hour_angle)
        hour_y = self.center_y + hour_len * math.sin(hour_angle)
        self.canvas.coords(self.hour_hand, self.center_x, self.center_y, hour_x, hour_y)
        
        # Минутная стрелка
        minute_x = self.center_x + minute_len * math.cos(minute_angle)
        minute_y = self.center_y + minute_len * math.sin(minute_angle)
        self.canvas.coords(self.minute_hand, self.center_x, self.center_y, minute_x, minute_y)
        
        # Секундная стрелка
        second_x = self.center_x + second_len * math.cos(second_angle)
        second_y = self.center_y + second_len * math.sin(second_angle)
        self.canvas.coords(self.second_hand, self.center_x, self.center_y, second_x, second_y)
        
        # Обновляем каждую секунду
        self.root.after(1000, self.update_clock)

if __name__ == "__main__":
    clock = AnimatedClock()
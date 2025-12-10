#!/usr/bin/env python3
"""
Эмулятор командной строки ОС - Вариант 8
Этап 1: REPL (Read-Eval-Print Loop)
"""

import os
import socket
import tkinter as tk
from tkinter import scrolledtext

class ShellEmulator:
    def __init__(self, root):
        self.root = root
        
        # Устанавливаем заголовок окна
        username = os.getlogin()  # Получаем имя пользователя
        hostname = socket.gethostname()  # Получаем имя компьютера
        self.root.title(f"Эмулятор - [{username}@{hostname}]")
        
        # Устанавливаем размер окна
        self.root.geometry("800x600")
        
        # Создаем элементы интерфейса
        self.create_widgets()
        
        # Словарь команд
        self.commands = {
            'ls': self.cmd_ls,
            'cd': self.cmd_cd,
            'exit': self.cmd_exit
        }
    
    def create_widgets(self):
        """Создание элементов интерфейса"""
        
        # Область вывода (история команд)
        self.output_area = scrolledtext.ScrolledText(
            self.root,
            wrap=tk.WORD,
            bg='black',
            fg='white',
            font=('Courier New', 10)
        )
        self.output_area.pack(expand=True, fill='both', padx=5, pady=5)
        self.output_area.config(state='disabled')  # Только для чтения
        
        # Приветственное сообщение
        self.print_output("Добро пожаловать в эмулятор командной строки!\n")
        self.print_output("Доступные команды: ls, cd, exit\n")
        self.print_output("Для справки по переменным: введите $HOME, $USER и т.д.\n")
        self.print_output("=" * 60 + "\n")
        
        # Фрейм для ввода команды
        input_frame = tk.Frame(self.root)
        input_frame.pack(fill='x', padx=5, pady=5)
        
        # Метка-приглашение
        self.prompt_label = tk.Label(
            input_frame,
            text="$> ",
            font=('Courier New', 12),
            bg='black',
            fg='green'
        )
        self.prompt_label.pack(side='left')
        
        # Поле ввода команды
        self.command_entry = tk.Entry(
            input_frame,
            font=('Courier New', 12),
            bg='black',
            fg='white',
            insertbackground='white'  # Цвет курсора
        )
        self.command_entry.pack(side='left', expand=True, fill='x', padx=(5, 0))
        self.command_entry.bind('<Return>', self.process_command)  # Enter для выполнения
        self.command_entry.focus_set()  # Фокус на поле ввода
        
        # Кнопка выполнения
        execute_button = tk.Button(
            input_frame,
            text="Выполнить",
            command=self.process_command,
            bg='green',
            fg='black'
        )
        execute_button.pack(side='left', padx=(5, 0))
    
    def print_output(self, text):
        """Вывод текста в область вывода"""
        self.output_area.config(state='normal')  # Включаем редактирование
        self.output_area.insert(tk.END, text)    # Добавляем текст
        self.output_area.see(tk.END)             # Прокручиваем вниз
        self.output_area.config(state='disabled') # Отключаем редактирование
    
    def expand_variables(self, text):
        """Раскрытие переменных окружения в тексте"""
        # Ищем все $VARIABLE в тексте
        words = text.split()
        expanded_words = []
        
        for word in words:
            if word.startswith('$'):
                var_name = word[1:]  # Убираем $
                var_value = os.environ.get(var_name, '')  # Получаем значение переменной
                expanded_words.append(var_value if var_value else word)
            else:
                expanded_words.append(word)
        
        return ' '.join(expanded_words)
    
    def parse_command(self, command_line):
        """Парсинг командной строки"""
        # Раскрываем переменные окружения
        expanded_line = self.expand_variables(command_line)
        
        # Разбиваем на части
        parts = expanded_line.split()
        if not parts:
            return None, []
        
        command = parts[0]
        args = parts[1:] if len(parts) > 1 else []
        
        return command, args
    
    def process_command(self, event=None):
        """Обработка введенной команды"""
        # Получаем команду из поля ввода
        command_line = self.command_entry.get().strip()
        
        if not command_line:
            return
        
        # Выводим приглашение и команду
        self.print_output(f"$> {command_line}\n")
        
        # Парсим команду
        command, args = self.parse_command(command_line)
        
        # Очищаем поле ввода
        self.command_entry.delete(0, tk.END)
        
        # Выполняем команду
        self.execute_command(command, args)
    
    def execute_command(self, command, args):
        """Выполнение команды"""
        if command is None:
            return
        
        if command in self.commands:
            # Вызываем функцию-обработчик команды
            self.commands[command](args)
        else:
            # Неизвестная команда
            self.print_output(f"Ошибка: неизвестная команда '{command}'\n")
            self.print_output("Доступные команды: ls, cd, exit\n")
    
    def cmd_ls(self, args):
        """Обработчик команды ls (заглушка)"""
        self.print_output(f"Команда: ls\n")
        self.print_output(f"Аргументы: {args}\n")
        self.print_output("(Заглушка: здесь будет список файлов)\n")
    
    def cmd_cd(self, args):
        """Обработчик команды cd (заглушка)"""
        self.print_output(f"Команда: cd\n")
        self.print_output(f"Аргументы: {args}\n")
        if args:
            self.print_output(f"(Заглушка: переход в директорию {args[0]})\n")
        else:
            self.print_output("(Заглушка: переход в домашнюю директорию)\n")
    
    def cmd_exit(self, args):
        """Обработчик команды exit"""
        self.print_output("Завершение работы эмулятора...\n")
        self.root.after(1000, self.root.destroy)  # Закрываем через 1 секунду

def main():
    """Основная функция"""
    root = tk.Tk()
    app = ShellEmulator(root)
    root.mainloop()

if __name__ == "__main__":
    main()
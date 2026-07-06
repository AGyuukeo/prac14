#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sys

def get_size(path):
    """
    Функция для получения размера файла или директории
    """
    try:
        if os.path.isfile(path):
            # Для файлов используем os.path.getsize
            return os.path.getsize(path)
        elif os.path.isdir(path):
            # Для директорий суммируем размер всех файлов
            total_size = 0
            for dirpath, dirnames, filenames in os.walk(path):
                for filename in filenames:
                    filepath = os.path.join(dirpath, filename)
                    try:
                        total_size += os.path.getsize(filepath)
                    except (OSError, FileNotFoundError):
                        continue
            return total_size
        else:
            return 0
    except (OSError, PermissionError):
        return 0

def format_size(size):
    """
    Функция для форматирования размера в читаемый вид
    """
    if size >= 1073741824:  # 1 GB
        return f"{size/1073741824:.2f} GB"
    elif size >= 1048576:   # 1 MB
        return f"{size/1048576:.2f} MB"
    elif size >= 1024:      # 1 KB
        return f"{size/1024:.2f} KB"
    else:
        return f"{size} B"

def analyze_directory():
    """
    Основная функция анализа директории
    """
    current_dir = os.getcwd()
    print("=" * 60)
    print("АНАЛИЗ РАЗМЕРА ФАЙЛОВ И ДИРЕКТОРИЙ")
    print(f"Текущая директория: {current_dir}")
    print("=" * 60)
    print()
    
    try:
        # Получаем список элементов в текущей директории
        items = os.listdir(current_dir)
        
        if not items:
            print("Директория пуста.")
            return
        
        # Вывод заголовка
        print(f"{'ТИП':<8} {'РАЗМЕР':<20} {'ИМЯ'}")
        print("-" * 60)
        
        # Цикл по всем элементам
        for item in items:
            item_path = os.path.join(current_dir, item)
            
            try:
                size = get_size(item_path)
                formatted_size = format_size(size)
                
                # Определяем тип объекта
                if os.path.isdir(item_path):
                    item_type = "[DIR]"
                elif os.path.isfile(item_path):
                    item_type = "[FILE]"
                elif os.path.islink(item_path):
                    item_type = "[LINK]"
                else:
                    item_type = "[OTHER]"
                
                print(f"{item_type:<8} {formatted_size:<20} {item}")
                
            except (OSError, PermissionError) as e:
                print(f"{'[ERROR]':<8} {'':<20} {item} (Ошибка доступа)")
                
    except (OSError, PermissionError) as e:
        print(f"Ошибка при чтении директории: {e}")
        sys.exit(1)

if __name__ == "__main__":
    analyze_directory()

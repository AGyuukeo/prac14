#!/bin/bash

# Функция для получения размера файла или директории в удобочитаемом формате
get_size() {
    local item="$1"
    if [ -f "$item" ]; then
        # Для файлов используем stat
        size=$(stat -c %s "$item" 2>/dev/null || stat -f %z "$item" 2>/dev/null)
        echo "$size"
    elif [ -d "$item" ]; then
        # Для директорий используем du
        size=$(du -sb "$item" 2>/dev/null | cut -f1)
        echo "$size"
    else
        echo "0"
    fi
}

# Функция для форматирования размера в читаемый вид (B, KB, MB, GB)
format_size() {
    local size=$1
    if [ $size -ge 1073741824 ]; then
        echo "$(echo "scale=2; $size/1073741824" | bc) GB"
    elif [ $size -ge 1048576 ]; then
        echo "$(echo "scale=2; $size/1048576" | bc) MB"
    elif [ $size -ge 1024 ]; then
        echo "$(echo "scale=2; $size/1024" | bc) KB"
    else
        echo "$size B"
    fi
}

# Основная функция анализа
analyze_directory() {
    echo "Анализ содержимого текущей директории: $(pwd)"
    echo "--------------------------------------------------"
    
    # Получаем список всех элементов в текущей директории
    items=(*)
    
    # Проверяем, не пуста ли директория
    if [ ${#items[@]} -eq 0 ] || [ "${items[0]}" = "*" ]; then
        echo "Директория пуста."
        return
    fi
    
    # Цикл по всем элементам
    for item in "${items[@]}"; do
        if [ -e "$item" ]; then
            size=$(get_size "$item")
            formatted_size=$(format_size $size)
            
            # Определяем тип объекта
            if [ -d "$item" ]; then
                type="DIR"
            elif [ -f "$item" ]; then
                type="FILE"
            else
                type="OTHER"
            fi
            
            printf "%-10s %-20s %s\n" "$type" "$formatted_size" "$item"
        fi
    done
}

# Запуск анализа
analyze_directory

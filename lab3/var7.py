import tkinter as tk
from tkinter import ttk, messagebox

length_units = {
    "метры": 1,
    "километры": 1000,
    "сантиметры": 0.01,
    "миллиметры": 0.001,
    "мили": 1609.34,
    "ярды": 0.9144,
    "футы": 0.3048
}

mass_units = {
    "килограммы": 1,
    "граммы": 0.001,
    "тонны": 1000,
    "фунты": 0.453592,
    "унции": 0.0283495
}

temperature_units = ["Цельсий", "Фаренгейт", "Кельвин"]

def convert():
    try:
        value = float(entry_value.get())
        from_unit = combo_from.get()
        to_unit = combo_to.get()
        category = combo_category.get()
        
        if category == "Длина":
            result = value * length_units[from_unit] / length_units[to_unit]
        elif category == "Масса":
            result = value * mass_units[from_unit] / mass_units[to_unit]
        elif category == "Температура":
            result = convert_temperature(value, from_unit, to_unit)
        else:
            result = "Неверная категория"
        
        label_result.config(text=f"Результат: {result}")
    except ValueError:
        messagebox.showerror("Ошибка", "Введите числовое значение")
    except KeyError:
        messagebox.showerror("Ошибка", "Выберите корректные единицы")

def convert_temperature(value, from_unit, to_unit):
    if from_unit == to_unit:
        return value
    if from_unit == "Фаренгейт":
        value = (value - 32) * 5/9
    elif from_unit == "Кельвин":
        value = value - 273.15
    if to_unit == "Фаренгейт":
        return value * 9/5 + 32
    elif to_unit == "Кельвин":
        return value + 273.15
    else:
        return value


def update_units(event):
    category = combo_category.get()
    if category == "Длина":
        combo_from['values'] = list(length_units.keys())
        combo_to['values'] = list(length_units.keys())
    elif category == "Масса":
        combo_from['values'] = list(mass_units.keys())
        combo_to['values'] = list(mass_units.keys())
    elif category == "Температура":
        combo_from['values'] = temperature_units
        combo_to['values'] = temperature_units
    combo_from.current(0)
    combo_to.current(1)


root = tk.Tk()
root.title("Конвертер физических величин")
root.geometry("400x250")
root.resizable(True, True)

menu = tk.Menu(root)
root.config(menu=menu)
file_menu = tk.Menu(menu, tearoff=0)
menu.add_cascade(label="Файл", menu=file_menu)
file_menu.add_command(label="Выход", command=root.quit)

tk.Label(root, text="Категория:").pack(pady=5)
combo_category = ttk.Combobox(root, values=["Длина", "Масса", "Температура"])
combo_category.current(0)
combo_category.pack()
combo_category.bind("<<ComboboxSelected>>", update_units)

tk.Label(root, text="Значение:").pack(pady=5)
entry_value = tk.Entry(root)
entry_value.pack()

tk.Label(root, text="Из единиц:").pack(pady=5)
combo_from = ttk.Combobox(root)
combo_from.pack()

tk.Label(root, text="В единицы:").pack(pady=5)
combo_to = ttk.Combobox(root)
combo_to.pack()

button_convert = tk.Button(root, text="Конвертировать", command=convert)
button_convert.pack(pady=10)

label_result = tk.Label(root, text="Результат: ")
label_result.pack()

update_units(None)

root.mainloop()
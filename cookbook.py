"""
Elegant Cookbook - Кулинарная книга с эстетичным дизайном
Приложение для управления рецептами с красивым интерфейсом в стиле "гурман"

Функциональность:
- Ввод названия блюда в Entry
- Добавление ингредиентов в Listbox
- Описание рецепта в Text
- Сохранение и загрузка рецептов
- Поиск по названию
- Эстетичный дизайн с мягкими цветами
"""

from tkinter import *
from tkinter import messagebox
import json
import os

class Recipe:
    """Класс для хранения рецепта"""
    def __init__(self, name, ingredients, description):
        self.name = name
        self.ingredients = ingredients
        self.description = description
    
    def to_dict(self):
        """Преобразование в словарь для сохранения в JSON"""
        return {
            'name': self.name,
            'ingredients': self.ingredients,
            'description': self.description
        }
    
    @classmethod
    def from_dict(cls, data):
        """Создание объекта из словаря"""
        return cls(data['name'], data['ingredients'], data['description'])

class ElegantCookbook:
    def __init__(self):
        self.recipes = []
        self.data_file = "recipes.json"
        self.load_recipes()
        self.setup_ui()
    
    def setup_ui(self):
        """Настройка пользовательского интерфейса"""
        self.root = Tk()
        self.root.title("Elegant Cookbook 🍲")
        self.root.geometry("700x800")
        self.root.config(bg="#FFF5E1")  # Мягкий бежевый фон
        
        # Шрифты для элегантности
        self.title_font = ("Helvetica", 20, "bold")
        self.label_font = ("Arial", 12)
        self.button_font = ("Arial", 10, "bold")
        
        self.create_widgets()
    
    def create_widgets(self):
        """Создание всех виджетов интерфейса"""
        # Заголовок
        title_label = Label(self.root, text="My Sexy Cookbook 🍽️", 
                           font=self.title_font, bg="#FFF5E1", fg="#D2691E")
        title_label.pack(pady=15)
        
        # Название блюда
        self.create_name_section()
        
        # Ингредиенты
        self.create_ingredients_section()
        
        # Описание рецепта
        self.create_description_section()
        
        # Кнопки действий
        self.create_action_buttons()
        
        # Список сохраненных рецептов
        self.create_recipes_list()
        
        # Поиск
        self.create_search_section()
        
        # Статус
        self.create_status_section()
    
    def create_name_section(self):
        """Секция для ввода названия блюда"""
        name_frame = Frame(self.root, bg="#FFF5E1")
        name_frame.pack(pady=8)
        
        Label(name_frame, text="Название блюда:", font=self.label_font, 
              bg="#FFF5E1", fg="#8B4513").pack(side=LEFT, padx=5)
        
        self.name_entry = Entry(name_frame, width=45, font=self.label_font, 
                               bg="#FFEFD5", fg="#000000", relief="flat")
        self.name_entry.pack(side=LEFT)
    
    def create_ingredients_section(self):
        """Секция для работы с ингредиентами"""
        # Добавление ингредиента
        ing_frame = Frame(self.root, bg="#FFF5E1")
        ing_frame.pack(pady=5)
        
        Label(ing_frame, text="Добавить ингредиент:", font=self.label_font, 
              bg="#FFF5E1", fg="#8B4513").pack(side=LEFT, padx=5)
        
        self.ing_entry = Entry(ing_frame, width=35, font=self.label_font, 
                              bg="#FFEFD5", fg="#000000", relief="flat")
        self.ing_entry.pack(side=LEFT)
        
        add_btn = Button(ing_frame, text="Добавить ➕", command=self.add_ingredient, 
                        font=self.button_font, bg="#CD853F", fg="#FFFFFF", relief="raised")
        add_btn.pack(side=LEFT, padx=5)
        
        # Список ингредиентов с прокруткой
        ing_list_frame = Frame(self.root, bg="#FFF5E1")
        ing_list_frame.pack(pady=5)
        
        Label(ing_list_frame, text="Ингредиенты:", font=self.label_font, 
              bg="#FFF5E1", fg="#8B4513").pack()
        
        ing_scroll = Scrollbar(ing_list_frame, orient=VERTICAL)
        ing_scroll.pack(side=RIGHT, fill=Y)
        
        self.ing_listbox = Listbox(ing_list_frame, height=6, width=55, 
                                  yscrollcommand=ing_scroll.set, font=self.label_font, 
                                  bg="#FFEFD5", fg="#000000", relief="flat")
        self.ing_listbox.pack(side=LEFT)
        ing_scroll.config(command=self.ing_listbox.yview)
    
    def create_description_section(self):
        """Секция для описания рецепта"""
        desc_frame = Frame(self.root, bg="#FFF5E1")
        desc_frame.pack(pady=8)
        
        Label(desc_frame, text="Описание рецепта:", font=self.label_font, 
              bg="#FFF5E1", fg="#8B4513").pack()
        
        self.desc_text = Text(self.root, height=8, width=70, font=self.label_font, 
                             bg="#FFEFD5", fg="#000000", relief="flat", wrap=WORD)
        self.desc_text.pack(pady=5)
    
    def create_action_buttons(self):
        """Кнопки для действий"""
        btn_frame = Frame(self.root, bg="#FFF5E1")
        btn_frame.pack(pady=10)
        
        save_btn = Button(btn_frame, text="Сохранить рецепт 💾", command=self.save_recipe, 
                         font=self.button_font, bg="#A52A2A", fg="#FFFFFF", relief="raised")
        save_btn.pack(side=LEFT, padx=10)
        
        clear_btn = Button(btn_frame, text="Очистить 🗑️", command=self.clear_fields, 
                          font=self.button_font, bg="#CD853F", fg="#FFFFFF", relief="raised")
        clear_btn.pack(side=LEFT, padx=10)
    
    def create_recipes_list(self):
        """Список сохраненных рецептов"""
        recipe_list_frame = Frame(self.root, bg="#FFF5E1")
        recipe_list_frame.pack(pady=8)
        
        Label(recipe_list_frame, text="Сохраненные рецепты:", font=self.label_font, 
              bg="#FFF5E1", fg="#8B4513").pack()
        
        recipe_scroll = Scrollbar(recipe_list_frame, orient=VERTICAL)
        recipe_scroll.pack(side=RIGHT, fill=Y)
        
        self.recipe_listbox = Listbox(recipe_list_frame, height=6, width=55, 
                                     yscrollcommand=recipe_scroll.set, font=self.label_font, 
                                     bg="#FFEFD5", fg="#000000", relief="flat")
        self.recipe_listbox.pack(side=LEFT)
        recipe_scroll.config(command=self.recipe_listbox.yview)
        self.recipe_listbox.bind("<<ListboxSelect>>", self.load_recipe)
    
    def create_search_section(self):
        """Секция поиска"""
        search_frame = Frame(self.root, bg="#FFF5E1")
        search_frame.pack(pady=8)
        
        Label(search_frame, text="Поиск рецептов:", font=self.label_font, 
              bg="#FFF5E1", fg="#8B4513").pack(side=LEFT, padx=5)
        
        self.search_entry = Entry(search_frame, width=35, font=self.label_font, 
                                 bg="#FFEFD5", fg="#000000", relief="flat")
        self.search_entry.pack(side=LEFT)
        
        search_btn = Button(search_frame, text="Найти 🔍", command=self.search_recipes, 
                           font=self.button_font, bg="#CD853F", fg="#FFFFFF", relief="raised")
        search_btn.pack(side=LEFT, padx=5)
    
    def create_status_section(self):
        """Секция статуса"""
        self.status_label = Label(self.root, text="", font=self.label_font, 
                                 bg="#FFF5E1", fg="#006400")
        self.status_label.pack(pady=5)
    
    def add_ingredient(self):
        """Добавление ингредиента в список"""
        ingredient = self.ing_entry.get().strip()
        if ingredient:
            self.ing_listbox.insert(END, ingredient)
            self.ing_entry.delete(0, END)
            self.update_status(f"Добавлен ингредиент: {ingredient}")
        else:
            messagebox.showwarning("Предупреждение", "Ингредиент не может быть пустым!")
    
    def save_recipe(self):
        """Сохранение рецепта"""
        name = self.name_entry.get().strip()
        ingredients = list(self.ing_listbox.get(0, END))
        description = self.desc_text.get("1.0", END).strip()
        
        # Проверки
        if not name:
            messagebox.showwarning("Предупреждение", "Название блюда не может быть пустым!")
            return
        if not ingredients:
            messagebox.showwarning("Предупреждение", "Добавьте хотя бы один ингредиент!")
            return
        if not description:
            messagebox.showwarning("Предупреждение", "Описание рецепта не может быть пустым!")
            return
        
        # Проверка на дубликаты
        for recipe in self.recipes:
            if recipe.name.lower() == name.lower():
                messagebox.showwarning("Предупреждение", "Рецепт с таким названием уже существует!")
                return
        
        # Создание и сохранение рецепта
        recipe = Recipe(name, ingredients, description)
        self.recipes.append(recipe)
        self.recipe_listbox.insert(END, name)
        self.save_recipes_to_file()
        self.clear_fields()
        messagebox.showinfo("Успех", "Рецепт сохранен!")
        self.update_status(f"Сохранен рецепт: {name} 🍴")
    
    def clear_fields(self):
        """Очистка всех полей"""
        self.name_entry.delete(0, END)
        self.ing_entry.delete(0, END)
        self.ing_listbox.delete(0, END)
        self.desc_text.delete("1.0", END)
        self.update_status("")
    
    def load_recipe(self, event):
        """Загрузка выбранного рецепта"""
        selection = self.recipe_listbox.curselection()
        if selection:
            index = selection[0]
            recipe = self.recipes[index]
            self.clear_fields()
            self.name_entry.insert(0, recipe.name)
            for ingredient in recipe.ingredients:
                self.ing_listbox.insert(END, ingredient)
            self.desc_text.insert("1.0", recipe.description)
            self.update_status(f"Загружен рецепт: {recipe.name} 📖")
    
    def search_recipes(self):
        """Поиск рецептов по названию"""
        query = self.search_entry.get().lower().strip()
        self.recipe_listbox.delete(0, END)
        found = False
        
        for recipe in self.recipes:
            if query in recipe.name.lower():
                self.recipe_listbox.insert(END, recipe.name)
                found = True
        
        if not found and query:
            messagebox.showinfo("Поиск", "Рецепты не найдены!")
            self.update_status("Поиск не дал результатов")
        elif not query:
            # Показать все рецепты если поиск пустой
            for recipe in self.recipes:
                self.recipe_listbox.insert(END, recipe.name)
            self.update_status("Показаны все рецепты")
        else:
            self.update_status(f"Найдено рецептов: {len([r for r in self.recipes if query in r.name.lower()])}")
    
    def update_status(self, message):
        """Обновление статусной строки"""
        self.status_label.config(text=message)
    
    def save_recipes_to_file(self):
        """Сохранение рецептов в JSON файл"""
        try:
            data = [recipe.to_dict() for recipe in self.recipes]
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось сохранить рецепты: {str(e)}")
    
    def load_recipes(self):
        """Загрузка рецептов из JSON файла"""
        try:
            if os.path.exists(self.data_file):
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.recipes = [Recipe.from_dict(recipe_data) for recipe_data in data]
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось загрузить рецепты: {str(e)}")
    
    def run(self):
        """Запуск приложения"""
        self.root.mainloop()

if __name__ == "__main__":
    app = ElegantCookbook()
    app.run()

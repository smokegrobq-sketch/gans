
# lab1.py — Класи для першої частини завдання
# Ім'я класу — "Gpt5Thinking" (назва моделі), як ви і просили "своє ім'я".
# Поля: name, surname, birth_year (усі з дефолтом None).
# Методи:
#   - calculate_course(): повертає курс за віком (17→1, 18→2, 19→3, 20→4, 21+→5), або None якщо рік невідомий.
#   - to_list(): повертає список [name, surname].
# Протектед/приватні методи також додані як приклад (_normalize_name, __age).

from dataclasses import dataclass, field
from typing import Optional, List
from datetime import date

@dataclass
class Gpt5Thinking:
    name: Optional[str] = field(default=None)
    surname: Optional[str] = field(default=None)
    birth_year: Optional[int] = field(default=None)

    def __post_init__(self):
        # приклад протектед-хелпера
        if self.name:
            self.name = self._normalize_name(self.name)
        if self.surname:
            self.surname = self._normalize_name(self.surname)

    def _normalize_name(self, s: str) -> str:
        """Протектед-метод: капіталізує ім'я/прізвище."""
        return s.strip().capitalize()

    def __age(self) -> Optional[int]:
        """Приватний-метод: рахує вік, якщо birth_year відомий."""
        if self.birth_year is None:
            return None
        return date.today().year - int(self.birth_year)

    def calculate_course(self) -> Optional[int]:
        age = self.__age()
        if age is None:
            return None
        # Просте правило мапінгу віку до курсу
        if age <= 16:
            return 0  # ще школяр
        if age == 17:
            return 1
        if age == 18:
            return 2
        if age == 19:
            return 3
        if age == 20:
            return 4
        return 5  # магістратура/старші курси

    def to_list(self) -> List[Optional[str]]:
        return [self.name, self.surname]

# Дочірній клас (розширює 3 атрибути до 6 та додає 2 нові методи)
@dataclass
class AdvancedThinking(Gpt5Thinking):
    faculty: Optional[str] = field(default=None)
    group: Optional[str] = field(default=None)
    student_id: Optional[str] = field(default=None)

    def full_name(self) -> str:
        """Новий метод: формує ПІБ у зручному форматі."""
        parts = [p for p in [self.surname, self.name] if p]
        return " ".join(parts) if parts else "Невідомо"

    def is_adult(self) -> Optional[bool]:
        """Новий метод: чи повнолітній студент (>=18)."""
        # Використовує приватний метод з базового класу через name mangling
        age = getattr(self, f"_Gpt5Thinking__age")()
        return None if age is None else age >= 18

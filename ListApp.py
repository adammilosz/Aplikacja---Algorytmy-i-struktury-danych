import tkinter as tk
from tkinter import ttk, messagebox

from main import (
    SinglyLinkedList,
    DoublyLinkedList,
    CircularSinglyLinkedList,
    CircularDoublyLinkedList,
    QueueFIFO,
    StackLIFO,
)


class AppGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Aplikacja List")
        self.root.geometry("760x420")

        self.struktury = {
            "Lista jednokierunkowa": SinglyLinkedList(),
            "Lista dwukierunkowa": DoublyLinkedList(),
            "Lista cykliczna jednokierunkowa": CircularSinglyLinkedList(),
            "Lista cykliczna dwukierunkowa": CircularDoublyLinkedList(),
            "Kolejka FIFO": QueueFIFO(),
            "Stos LIFO": StackLIFO(),
        }

        self.wybor = tk.StringVar(value="Lista jednokierunkowa")
        self.wejscie = tk.StringVar()
        self.info_var = tk.StringVar()
        self.wynik_var = tk.StringVar(value="Wynik ostatniej operacji: brak")

        top = tk.Frame(root, padx=10, pady=8)
        top.pack(fill="x")

        tk.Label(top, text="Struktura:").pack(side="left")
        combo = ttk.Combobox(top, textvariable=self.wybor, values=list(self.struktury.keys()), state="readonly", width=30)
        combo.pack(side="left", padx=6)
        combo.bind("<<ComboboxSelected>>", lambda _e: self.odswiez_przyciski())

        tk.Label(top, text="Liczba:").pack(side="left", padx=(10, 4))
        tk.Entry(top, textvariable=self.wejscie, width=12).pack(side="left")

        self.panel_przyciskow = tk.Frame(root, padx=10, pady=4)
        self.panel_przyciskow.pack(fill="x")

        self.canvas = tk.Canvas(root, bg="white", height=160)
        self.canvas.pack(fill="x", padx=10, pady=8)

        tk.Label(root, textvariable=self.info_var, anchor="w").pack(fill="x", padx=10)
        tk.Label(root, textvariable=self.wynik_var, anchor="w").pack(fill="x", padx=10, pady=4)

        self.odswiez_przyciski()

    def pobierz_int(self):
        tekst = self.wejscie.get().strip()
        try:
            if "." in tekst or "," in tekst:
                raise ValueError
            val = int(tekst)
            self.wejscie.set("")
            return val
        except ValueError:
            komunikat = f"Błąd: '{tekst}' nie jest liczbą całkowitą." if tekst else "Błąd: wpisz liczbę całkowitą."
            messagebox.showerror("Niepoprawny wpis", komunikat)
            self.wynik_var.set(f"Wynik ostatniej operacji: {komunikat}")
            return None

    def wykonaj(self, akcja, opis, wymaga_liczby=False, czy_dodawanie=False):
        if wymaga_liczby:
            val = self.pobierz_int()
            if val is None:
                return
            rezultat = akcja(val)
            if czy_dodawanie:
                self.wynik_var.set(f"Wynik ostatniej operacji ({opis} {val}): dodano")
            else:
                self.wynik_var.set(f"Wynik ostatniej operacji ({opis} {val}): {rezultat if rezultat is not None else 'brak wartości'}")
        else:
            rezultat = akcja()
            self.wynik_var.set(f"Wynik ostatniej operacji ({opis}): {rezultat}")
        self.odswiez_widok()

    def odswiez_przyciski(self):
        for w in self.panel_przyciskow.winfo_children():
            w.destroy()

        obj = self.struktury[self.wybor.get()]

        if isinstance(obj, QueueFIFO):
            przyciski = [
                ("Enqueue", lambda: self.wykonaj(obj.enqueue, "enqueue", True, True)),
                ("Dequeue", lambda: self.wykonaj(obj.dequeue, "dequeue")),
                ("Peek", lambda: self.wykonaj(obj.peek, "peek")),
            ]
        elif isinstance(obj, StackLIFO):
            przyciski = [
                ("Push", lambda: self.wykonaj(obj.push, "push", True, True)),
                ("Pop", lambda: self.wykonaj(obj.pop, "pop")),
            ]
        else:
            przyciski = [
                ("Dodaj początek", lambda: self.wykonaj(obj.add_at_beginning, "add_at_beginning", True, True)),
                ("Dodaj koniec", lambda: self.wykonaj(obj.add_at_end, "add_at_end", True, True)),
                ("Usuń początek", lambda: self.wykonaj(obj.remove_from_beginning, "remove_from_beginning")),
                ("Usuń koniec", lambda: self.wykonaj(obj.remove_from_end, "remove_from_end")),
                ("Usuń wartość", lambda: self.wykonaj(obj.remove_value, "remove_value", True)),
                ("Szukaj (find)", lambda: self.wykonaj(lambda v: obj.find(v).value if obj.find(v) else None, "find", True)),
            ]

        for tekst, cmd in przyciski:
            tk.Button(self.panel_przyciskow, text=tekst, command=cmd).pack(side="left", padx=4, pady=2)

        self.odswiez_widok()

    def odswiez_widok(self):
        self.canvas.delete("all")
        obj = self.struktury[self.wybor.get()]
        baza = obj.lista if isinstance(obj, (QueueFIFO, StackLIFO)) else obj

        if isinstance(baza, (DoublyLinkedList, CircularDoublyLinkedList)):
            wartosci = list(reversed(baza.to_list_reverse()))
        else:
            wartosci = baza.to_list()

        head_txt = baza.head.value if baza.head else "None"
        tail_txt = baza.tail.value if baza.tail else "None"
        self.info_var.set(f"Początek: {head_txt} | Koniec: {tail_txt} | Liczba elementów: {baza.count_elements()}")

        if not wartosci:
            return

        is_doubly = isinstance(obj, (DoublyLinkedList, CircularDoublyLinkedList))
        is_circular = isinstance(obj, (CircularSinglyLinkedList, CircularDoublyLinkedList))

        x, y, w, h, gap = 25, 50, 60, 38, 30
        for i, val in enumerate(wartosci):
            x1, x2 = x + i * (w + gap), x + i * (w + gap) + w
            self.canvas.create_rectangle(x1, y, x2, y + h)
            self.canvas.create_text((x1 + x2) / 2, y + h / 2, text=str(val))

            if i == 0:
                self.canvas.create_text((x1 + x2) / 2, y - 12, text="HEAD")
            if i == len(wartosci) - 1:
                self.canvas.create_text((x1 + x2) / 2, y - 24 if i == 0 else y - 12, text="TAIL")

            if i < len(wartosci) - 1:
                nx = x2 + gap
                if is_doubly:
                    self.canvas.create_line(x2, y + 12, nx, y + 12, arrow=tk.LAST)
                    self.canvas.create_line(nx, y + 26, x2, y + 26, arrow=tk.LAST)
                else:
                    self.canvas.create_line(x2, y + h / 2, nx, y + h / 2, arrow=tk.LAST)

        if is_circular:
            first_x = x + w / 2
            last_x = x + (len(wartosci) - 1) * (w + gap) + w / 2
            loop_y = y + h + 22
            self.canvas.create_line(last_x, y + h, last_x, loop_y, first_x, loop_y, first_x, y + h, arrow=tk.LAST)
            self.canvas.create_text((first_x + last_x) / 2, loop_y + 12, text="powrót do początku")


if __name__ == "__main__":
    app_window = tk.Tk()
    AppGUI(app_window)
    app_window.mainloop()
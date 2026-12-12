from datetime import date, datetime
import tkinter as tk
from tkinter import messagebox, ttk
from item import InventoryItem
from sorting import insertion_sort_by_expiration
from structures import OrderQueue, StorageStack


class InventoryApp:
    # GUI for the restaurant inventory tracker

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Restaurant Digital Inventory Tracker")
        self.root.geometry("1180x580")
        self.root.configure(padx=14, pady=14)
        self.receiving_queue = OrderQueue()
        self.storage_stack = StorageStack()
        self.sorted_items: list[InventoryItem] = []
        self._build_ui()
        self._refresh_views()

    def _build_ui(self) -> None:
        # Top section where user inputs data
        input_frame = ttk.LabelFrame(self.root, text="Log ordered items", padding=10)
        input_frame.pack(fill="x", pady=(0, 12))

        ttk.Label(input_frame, text="Item Name:").grid(row=0, column=0, sticky="w", padx=(0, 6))
        self.name_var = tk.StringVar()
        ttk.Entry(input_frame, textvariable=self.name_var, width=20).grid(row=0, column=1, padx=(0, 12))

        ttk.Label(input_frame, text="Quantity:").grid(row=0, column=2, sticky="w", padx=(0, 6))
        self.qty_var = tk.StringVar()
        ttk.Entry(input_frame, textvariable=self.qty_var, width=8).grid(row=0, column=3, padx=(0, 12))

        ttk.Label(input_frame, text="Category:").grid(row=0, column=4, sticky="w", padx=(0, 6))
        self.category_var = tk.StringVar(value="Produce")
        category_box = ttk.Combobox(
            input_frame,
            textvariable=self.category_var,
            values=["Produce", "Dairy", "Meat", "Dry Goods", "Drinks"],
            state="readonly",
            width=15)
        category_box.grid(row=0, column=5, padx=(0, 12))

        ttk.Label(input_frame, text="Expires (YYYY-MM-DD):").grid(row=0, column=6, sticky="w", padx=(0, 6))
        self.exp_var = tk.StringVar(value=date.today().isoformat())
        ttk.Entry(input_frame, textvariable=self.exp_var, width=13).grid(row=0, column=7, padx=(0, 12))

        ttk.Button(input_frame, text="Add to inventory queue", command=self.add_item).grid(row=0, column=8)

        # Columns
        columns_frame = ttk.Frame(self.root)
        columns_frame.pack(fill="both", expand=True)
        columns_frame.columnconfigure(0, weight=1)
        columns_frame.columnconfigure(1, weight=1)
        columns_frame.columnconfigure(2, weight=1)
        columns_frame.rowconfigure(0, weight=1)

        # Queue column
        queue_frame = ttk.LabelFrame(columns_frame, text="Order Queue:", padding=8)
        queue_frame.grid(row=0, column=0, sticky="nsew", padx=(0, 6))

        self.queue_list = tk.Listbox(queue_frame, font=("Consolas", 10))
        self.queue_list.pack(fill="both", expand=True, pady=(0, 8))

        ttk.Button(queue_frame, text="Stock next item", command=self.stock_next).pack(fill="x")

        # Stack column
        stack_frame = ttk.LabelFrame(columns_frame, text="Storage:", padding=8)
        stack_frame.grid(row=0, column=1, sticky="nsew", padx=6)

        self.stack_list = tk.Listbox(stack_frame, font=("Consolas", 10))
        self.stack_list.pack(fill="both", expand=True, pady=(0, 8))

        ttk.Button(stack_frame, text="Pull front item", command=self.pull_top_item).pack(fill="x")

        # Sorted list column
        priority_frame = ttk.LabelFrame(columns_frame, text="Items that need to be pulled first:", padding=8)
        priority_frame.grid(row=0, column=2, sticky="nsew", padx=(6, 0))

        self.priority_list = tk.Listbox(priority_frame, font=("Consolas", 10))
        self.priority_list.pack(fill="both", expand=True, pady=(0, 8))

        self.status_label = ttk.Label(priority_frame, text="Click an item to pull from storage")
        self.status_label.pack(anchor="w")

        ttk.Button(priority_frame, text="Pull selected item", command=self.pull_selected_item,).pack(fill="x", pady=(6, 0))

    def add_item(self) -> None:
        # Method for add inventory button
        name = self.name_var.get().strip()
        raw_qty = self.qty_var.get().strip()
        category = self.category_var.get().strip()
        raw_date = self.exp_var.get().strip()

        if not name:
            messagebox.showerror("Input error", "Please enter an item name.")
            return

        try:
            quantity = int(raw_qty)
            exp_date = datetime.strptime(raw_date, "%Y-%m-%d").date()
            item = InventoryItem(name, quantity, category, exp_date)
        except ValueError as err:
            messagebox.showerror("Invalid input", f"Incorrect input:\n{err}")
            return

        self.receiving_queue.enqueue(item)
        self.name_var.set("")
        self.qty_var.set("")
        self._refresh_views()

    def stock_next(self) -> None:
        # Method for stock next item button
        if self.receiving_queue.is_empty():
            messagebox.showinfo("Queue empty", "No items need to be stocked.")
            return

        item = self.receiving_queue.dequeue()
        self.storage_stack.push(item)
        self._refresh_views()

    def pull_top_item(self) -> None:
        # Method for pull front item button
        if self.storage_stack.is_empty():
            messagebox.showinfo("Storage empty", "No items in storage.")
            return

        removed = self.storage_stack.pop()
        messagebox.showinfo("Item pulled", f"Pulled {removed.name} ({removed.quantity} units) from front of shelf.")
        self._refresh_views()

    def pull_selected_item(self) -> None:
        # Method for pull selected item button
        if self.storage_stack.is_empty():
            messagebox.showinfo("Shelf empty", "No items in storage.")
            return

        selection = self.priority_list.curselection()
        if not selection:
            messagebox.showinfo("No selection", "Click an item to select it.")
            return

        target_item = self.sorted_items[selection[0]]

        # Temporarily unstack newer items until target_item
        temp_stack = StorageStack()
        while not self.storage_stack.is_empty() and self.storage_stack.peek() is not target_item:
            temp_stack.push(self.storage_stack.pop())

        # Pop target item
        removed = self.storage_stack.pop()

        # Restack items back in original order
        while not temp_stack.is_empty():
            self.storage_stack.push(temp_stack.pop())

        messagebox.showinfo("Item Pulled", f"Pulled {removed.name} ({removed.quantity} units, expires {removed.expiration_date}) from shelf.")
        self._refresh_views()

    def _refresh_views(self) -> None:
        # Method to refresh the columns
        today = date.today()

        # Refreshes queue
        self.queue_list.delete(0, tk.END)
        for num, item in enumerate(self.receiving_queue.get_all(), start=1):
            self.queue_list.insert(tk.END, f"{num}. {item.name} - {item.category} ({item.quantity}) Exp: {item.expiration_date}")

        # Refreshes stack
        self.stack_list.delete(0, tk.END)
        stored_items = list(reversed(self.storage_stack.get_all()))
        for num, item in enumerate(stored_items, start=1):
            self.stack_list.insert(tk.END, f"{num}. {item.name} - {item.category} ({item.quantity}) Exp: {item.expiration_date}")

        # Refreshes sorted items
        self.priority_list.delete(0, tk.END)
        self.sorted_items = insertion_sort_by_expiration(self.storage_stack.get_all())
        for num, item in enumerate(self.sorted_items, start=1):
            days_left = item.days_until_expiration(today)
            self.priority_list.insert(tk.END, f"{num}. {item.name} ({item.quantity}): {days_left}d left")
            if days_left <= 2:
                # Extra feature to change font color to red for items that expire in 2 days or less
                self.priority_list.itemconfig(tk.END, fg="red")


def main() -> None:
    root = tk.Tk()
    InventoryApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
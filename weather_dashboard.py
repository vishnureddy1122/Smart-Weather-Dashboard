import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from concurrent.futures import ThreadPoolExecutor
import requests
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from weather_api import WeatherAPI
from file_manager import FileManager


class WeatherDashboard:
    def __init__(self, root):
        self.root = root
        self.api = WeatherAPI()
        self.files = FileManager()
        self.result = None
        self.executor = ThreadPoolExecutor(max_workers=1)
        root.title('Smart Weather Dashboard')
        root.geometry('850x720')
        root.minsize(650, 600)
        root.protocol('WM_DELETE_WINDOW', self.close)
        panel = ttk.Frame(root, padding=16)
        panel.pack(fill='both', expand=True)
        ttk.Label(panel, text='Smart Weather Dashboard', font=('Arial', 22, 'bold')).pack(anchor='w')
        search = ttk.Frame(panel)
        search.pack(fill='x', pady=12)
        self.city = tk.StringVar(value='Hyderabad')
        ttk.Entry(search, textvariable=self.city).pack(side='left', fill='x', expand=True)
        self.search_button = ttk.Button(search, text='Search', command=self.search)
        self.search_button.pack(side='left', padx=6)
        self.info = tk.StringVar(value='Search for a city to view its weather.')
        ttk.Label(panel, textvariable=self.info, font=('Arial', 14), wraplength=600).pack(anchor='w', pady=8)
        self.figure = Figure(figsize=(7, 3), dpi=100, layout='tight')
        self.axes = self.figure.add_subplot(111)
        self.axes.set_title('Seven-day temperature forecast')
        self.canvas = FigureCanvasTkAgg(self.figure, master=panel)
        self.canvas.get_tk_widget().pack(fill='both', expand=True)
        self.tree = ttk.Treeview(panel, columns=('date', 'low', 'high', 'condition'), show='headings', height=7)
        for key, label in [('date','Date'), ('low','Min °C'), ('high','Max °C'), ('condition','Conditions')]:
            self.tree.heading(key, text=label)
            self.tree.column(key, width=120)
        self.tree.pack(fill='x', pady=8)
        actions = ttk.Frame(panel)
        actions.pack(fill='x')
        self.favourite = ttk.Combobox(actions, state='readonly', width=18)
        self.favourite.pack(side='left')
        self.favourite.bind('<<ComboboxSelected>>', self.select_favourite)
        for label, command in [('Save favourite', self.save_favourite), ('Remove', self.remove_favourite), ('Export CSV', self.export)]:
            ttk.Button(actions, text=label, command=command).pack(side='left', padx=3)
        self.status = tk.StringVar(value='Ready | Weather data: Open-Meteo')
        ttk.Label(panel, textvariable=self.status).pack(anchor='w', pady=5)
        self.refresh_favourites()

    def search(self):
        city = self.city.get().strip()
        if not city:
            messagebox.showwarning('Input', 'Enter a city name.')
            return
        self.search_button.config(state='disabled')
        self.status.set('Loading weather...')
        future = self.executor.submit(self.api.get_weather, city)
        self.root.after(100, self.check_result, future)

    def check_result(self, future):
        if not future.done():
            self.root.after(100, self.check_result, future)
            return
        try:
            location, weather = future.result()
            self.display(location, weather)
            self.result = (location, weather)
            self.status.set('Weather loaded | Source: Open-Meteo')
        except (requests.RequestException, ValueError, KeyError, TypeError) as error:
            self.status.set('Search failed. Previous results, if any, are retained.')
            messagebox.showerror('Weather error', str(error))
        finally:
            self.search_button.config(state='normal')

    def display(self, location, weather):
        current = weather['current']
        daily = weather['daily']
        dates = daily['time']
        lows = daily['temperature_2m_min']
        highs = daily['temperature_2m_max']
        codes = daily['weather_code']
        summary = (f"{location['name']}, {location.get('country', '')} | {current['temperature_2m']} °C\n"
                   f"{self.api.description(current['weather_code'])} | Feels like {current['apparent_temperature']} °C\n"
                   f"Humidity: {current['relative_humidity_2m']}% | Wind: {current['wind_speed_10m']} km/h")
        self.info.set(summary)
        self.axes.clear()
        self.axes.plot(dates, highs, marker='o', label='Maximum')
        self.axes.plot(dates, lows, marker='o', label='Minimum')
        self.axes.set_ylabel('Temperature (°C)')
        self.axes.set_title('Seven-day forecast')
        self.axes.tick_params(axis='x', labelrotation=25)
        self.axes.legend()
        self.axes.grid(alpha=0.25)
        self.canvas.draw()
        self.tree.delete(*self.tree.get_children())
        for date, low, high, code in zip(dates, lows, highs, codes):
            self.tree.insert('', 'end', values=(date, low, high, self.api.description(code)))

    def refresh_favourites(self):
        try:
            self.favourite['values'] = self.files.load()
        except (OSError, ValueError) as error:
            messagebox.showerror('File error', str(error))

    def select_favourite(self, event):
        self.city.set(self.favourite.get())
        if str(self.search_button['state']) != 'disabled':
            self.search()

    def save_favourite(self):
        if not self.result:
            messagebox.showinfo('Favourite', 'Search for a city first.')
            return
        try:
            cities = self.files.load()
            city = self.result[0]['name']
            if city not in cities:
                cities.append(city)
                self.files.save(cities)
            self.refresh_favourites()
            self.favourite.set(city)
        except (OSError, ValueError) as error:
            messagebox.showerror('File error', str(error))

    def remove_favourite(self):
        try:
            cities = self.files.load()
            if self.favourite.get() in cities:
                cities.remove(self.favourite.get())
                self.files.save(cities)
                self.favourite.set('')
                self.refresh_favourites()
        except (OSError, ValueError) as error:
            messagebox.showerror('File error', str(error))

    def export(self):
        if not self.result:
            messagebox.showinfo('Export', 'Search for a city first.')
            return
        path = filedialog.asksaveasfilename(defaultextension='.csv', filetypes=[('CSV files', '*.csv')])
        if path:
            try:
                self.files.export(path, self.result[0]['name'], self.result[1]['daily'])
                messagebox.showinfo('Export', 'Forecast saved.')
            except (OSError, ValueError, KeyError) as error:
                messagebox.showerror('Export error', str(error))

    def close(self):
        self.executor.shutdown(wait=False, cancel_futures=True)
        self.root.destroy()
